#!/usr/bin/env python3
"""What the campaign's archive holds, and whether its score leads to hard answers (tested one colour down, where some are known).

  archive  recheck a sample: planar layers, colours needed, recorded counts, and whether a map could need ten colours
  walks    from hard maps in the archive, make random flips: how do the score and two other signals change with distance?
           The same numbers are shown for stuck.jsonl, the best maps of 24 searches from random starts.
  finish   add the one edge that a stuck map lacks, shrink to a critical graph, draw that from scratch: hard or easy?
  redraw   how fast can the library's graphs be split into two planar layers from scratch?
  cone     join one new point to every point of a library graph: that needs ten colours. How many edges do not fit?

archive, walks and finish use the engine (tools/earth_moon_campaign.py build). finish, redraw and cone need --splitter,
the program built from validation/lower-bound/flip-annealing/src/beta_anneal.cpp.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import count
import json
from multiprocessing import Pool
from pathlib import Path
import random
import subprocess
import tempfile
import time

import networkx as nx

from hard_graphs import HERE, archive, colourable, edges_of, fractional_chromatic, graph, shrink

NATIVE = HERE.parents[3] / "tools" / "native"
STEPS = [1, 2, 3, 5, 8, 12, 20, 40]
QUIET = getattr(subprocess, "CREATE_NO_WINDOW", 0)
serial = count()


def call(program, *options):
    return subprocess.run([str(program), *map(str, options)], capture_output=True, text=True, check=True, creationflags=QUIET).stdout


def graph_file(folder, n, edges):
    path = Path(folder) / f"{next(serial)}.txt"
    path.write_text(f"{n} {len(edges)}\n" + "\n".join(f"{u} {v}" for u, v in edges))
    return path


def oriented(layer):
    """Directed edge -> third corner of the triangle on its left, from triangles listed in any order."""
    p = [ord(c) - 97 for c in layer]
    faces = {frozenset(f): f for f in zip(p[::3], p[1::3], p[2::3])}
    third, todo = {}, [next(iter(faces.values()))]
    while todo:
        a, b, c = todo.pop()
        if (a, b) in third:
            continue
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            third[x, y] = z
        for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
            if (y, x) not in third:
                todo.append(next((y, x, w) for f in faces if x in f and y in f and z not in f for w in f - {x, y}))
    return third


def flip(layers, rng):
    """One random edge flip that keeps its layer a simple triangulation."""
    while True:
        t = rng.choice(layers)
        a, b = rng.choice(list(t))
        c, d = t[a, b], t[b, a]
        if (c, d) in t:
            continue
        for x, y, z in ((a, b, c), (b, a, d)):
            del t[x, y], t[y, z], t[z, x]
        for x, y, z in ((a, d, c), (d, b, c)):
            t[x, y], t[y, z], t[z, x] = z, x, y
        return


def look(engine, folder, n, edges):
    """Eight-colourings left, and the share of them in which each unjoined pair has one colour."""
    path = graph_file(folder, n, edges)
    lines = call(engine, "count", 8, path).split("\n")
    total = float(lines[0]) if lines[0] != "heavy" else None
    pairs = [x.split() for x in lines[1:] if x] if total else []
    return total, {(int(a), int(b)): float(s) / total for a, b, s in pairs if (int(a), int(b)) not in edges}


def recheck(args, folder):
    def inspect(row):
        n, two = row["n"], list(map(edges_of, row["layers"]))
        g, climb = nx.Graph(list(two[0] | two[1])), row["pool"] == "climb"
        planar = all(len(e) == 3 * n - 6 and nx.check_planarity(nx.Graph(list(e)))[0] for e in two)
        good = float(call(args.engine, "count", 9, graph_file(folder, n, list(g.edges))).split("\n")[0]) == row["count"] if climb else not colourable(g, 8)
        core = nx.k_core(g, 9)
        return climb, planar, good, len(core), core.number_of_edges(), n, sum(max(0, 9 - d) for _, d in g.degree())

    rows = archive()
    pick = [r for kind in ("climb", "wander") for r in random.Random(args.seed).sample([r for r in rows if r["pool"] == kind], args.sample)]
    with ThreadPoolExecutor(args.workers) as pool:
        done = list(pool.map(inspect, pick))
    for climb, name, claim in ((True, "climb maps", "recorded count exact"), (False, "hard maps", "need nine colours")):
        mine = [d for d in done if d[0] == climb]
        print(f"{name}: {len(mine)}; layers planar and full {sum(d[1] for d in mine)}; {claim} {sum(d[2] for d in mine)}; "
              f"points and edges left after removing points with 8 or fewer neighbours: {dict(Counter((d[3], d[4]) for d in mine).most_common())}")
    print("fewest neighbours missing for 9 at every point, by size:",
          {n: min(d[6] for d in done if d[0] and d[5] == n) for n in sorted({d[5] for d in done if d[0]})})


def stuck():
    return [json.loads(x) for x in (HERE / "stuck.jsonl").open(encoding="utf-8")]


def quarters(values, digits=0):
    v = sorted(values)
    return " / ".join(f"{v[min(len(v) - 1, int(p * len(v)))]:,.{digits}f}" for p in (.25, .5, .75))


def signals(engine, folder, n, edges):
    """Colourings left; the largest matching share of any unjoined pair; the same for pairs that can be joined without
    making the graph easy (fractional value above 8)."""
    total, share = look(engine, folder, n, edges)
    if not total:
        return total, None, None
    order = sorted(share.items(), key=lambda x: -x[1])
    return total, order[0][1], next((s for p, s in order if fractional_chromatic(n, sorted(edges | {p}))["lower"] <= 8), 0)


def walk(task):
    engine, row, repeat = task
    with tempfile.TemporaryDirectory() as folder:
        if repeat is None:
            return [("stuck", *signals(engine, folder, row["n"], set.union(*map(edges_of, row["layers"]))), row["n"])]
        rng, layers, out, done = random.Random(f"{row['hash']}-{repeat}"), list(map(oriented, row["layers"])), [], 0
        for d in STEPS:
            while done < d:
                flip(layers, rng)
                done += 1
            out.append((d, *signals(engine, folder, row["n"], {tuple(sorted(e)) for t in layers for e in t}), row["n"]))
        return out


def walks(args, folder):
    hard = [r for r in archive() if r["pool"] == "wander"]
    tasks = [(args.engine, r, None) for r in stuck()]
    tasks += [(args.engine, r, i) for r in random.Random(args.seed).sample(hard, args.sample) for i in range(3)]
    with Pool(args.workers) as pool:
        states = [s for walked in pool.imap_unordered(walk, tasks) for s in walked]
    print("flips from an answer | maps | still an answer | quarter / median / three quarters of: eight-colourings | largest matching share | the same, only pairs that keep it hard")
    for d in [*STEPS, "stuck"]:
        rows = [s for s in states if s[0] == d and s[1] is not None]
        left = [s for s in rows if s[1]]
        print(f"{d!s:>5} | {len(rows)} | {len(rows) - len(left)} | " + " | ".join(quarters([s[c] for s in left], 2 * (c > 1)) for c in (1, 2, 3)))
    pairs = [(a, b) for a in states for b in states if a[0] in (1, 2, 3) and a[1] and b[0] == "stuck" and a[4] == b[4]]
    for c, name, sign in ((1, "fewest colourings", -1), (2, "largest share", 1), (3, "largest share, only pairs that keep it hard", 1)):
        wins = sum((sign * a[c] > sign * b[c]) + (a[c] == b[c]) / 2 for a, b in pairs)
        print(f"a map 1 to 3 flips from an answer beats a dead end of the same size in {wins:.0f} of {len(pairs)} pairs ({wins / len(pairs):.0%}) by: {name}")


def split(args, folder, g, seconds, seed=1):
    """Fewest edges that the splitter leaves out of two planar layers, and the time it took."""
    g = nx.convert_node_labels_to_integers(g)
    path, began = graph_file(folder, len(g), list(g.edges)), time.time()
    out = Path(f"{path}.layers")
    left = json.loads(call(args.splitter, path, seconds, seed, 0.8, 0.12, 1, out))["best_uncovered"]
    took = time.time() - began
    if left == 0:  # check the drawing itself
        rows = [tuple(map(int, x.split())) for x in out.read_text().split("\n")[1:] if x]
        layers = [{tuple(sorted(r[1:])) for r in rows if r[0] == i} for i in (0, 1)]
        assert {tuple(sorted(e)) for e in g.edges} <= layers[0] | layers[1]
        assert all(nx.check_planarity(nx.Graph(list(x)))[0] for x in layers)
    return left, took


def finish(args, folder):
    def attempt(task):
        i, row, seed = task
        rng, edges = random.Random(f"{i}-{seed}"), set.union(*map(edges_of, row["layers"]))
        total, share = look(args.engine, folder, row["n"], edges)
        forced = [p for p, s in share.items() if s == 1]
        if not forced:
            return None
        g = shrink(nx.Graph([*edges, rng.choice(forced)]), rng)
        return i, g, split(args, folder, g, 2)[0]

    with ThreadPoolExecutor(args.workers) as pool:
        done = [r for r in pool.map(attempt, [(i, r, s) for i, r in enumerate(stuck()) for s in range(6)]) if r]
    kinds = []
    for _, g, left in done:
        if not any(nx.faster_could_be_isomorphic(g, h) and nx.is_isomorphic(g, h) for h, _ in kinds):
            kinds.append((g, left))
    value = [(fractional_chromatic(len(g), sorted(nx.convert_node_labels_to_integers(g).edges))["lower"], left) for g, left in kinds]
    print(f"{len({i for i, _, _ in done})} of {len(stuck())} stuck maps lack a single edge; {len(done)} critical graphs, {len(kinds)} different")
    print("edges left out by the new drawing:", dict(sorted(Counter(left for _, left in value).items())))
    print("hard (fractional value at most 8):", sum(f <= 8 for f, _ in value), "; easy:", sum(f > 8 for f, _ in value),
          "; values:", ", ".join(map(str, sorted({f for f, _ in value}))))


def redraw(args, folder):
    rows = [json.loads(x) for x in (HERE / "critical.jsonl").open(encoding="utf-8")]
    rows = random.Random(args.seed).sample(rows, min(args.sample, len(rows)))
    with ThreadPoolExecutor(args.workers) as pool:
        done = list(pool.map(lambda r: split(args, folder, graph(r), args.seconds), rows))
    times = sorted(t for left, t in done if left == 0)
    print(f"{len(times)} of {len(rows)} hard graphs split completely within {args.seconds} s; "
          f"median {times[len(times) // 2]:.2f} s, slowest {times[-1]:.2f} s; edges left in the others: {[left for left, _ in done if left]}")
    k7e, c5 = nx.complete_graph(7), nx.cycle_graph(5)
    k7e.remove_edge(0, 1)
    join = nx.compose(nx.disjoint_union(k7e, c5), nx.Graph([(i, 7 + j) for i in range(7) for j in range(5)]))
    for name, g in (("K9", nx.complete_graph(9)), ("K10", nx.complete_graph(10)), ("(K7 minus an edge) joined to C5, CLM-0140", join)):
        print(f"known not to split: {name}: {split(args, folder, g, args.seconds)[0]} left out")


def cone(args, folder):
    """Only graphs with at most two edges over the limit 6n - 12 for two planar layers on n points are tried."""
    rows = [json.loads(x) for x in (HERE / "critical.jsonl").open(encoding="utf-8")]
    rows = [r for r in rows if r["m"] + r["n"] <= 6 * (r["n"] + 1) - 12 + 2]

    def attempt(r):
        g = graph(r)
        g.add_edges_from([(r["n"], v) for v in range(r["n"])])
        return split(args, folder, g, args.seconds)[0]

    with ThreadPoolExecutor(args.workers) as pool:
        left = list(pool.map(attempt, rows))
    print(f"{len(rows)} graphs tried, {args.seconds} s each; fewest edges left out: {dict(sorted(Counter(left).items()))}")
    for x, r in sorted(zip(left, rows), key=lambda y: y[0])[:8]:
        print(f"  {r['id']}: {x} left out; {r['n']} points, {r['m']} edges, clique {r['clique']}, universal points {r['join'].count(1)}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=("archive", "walks", "finish", "redraw", "cone"))
    p.add_argument("--engine", type=Path, default=next(iter(NATIVE.glob("earth_moon_mould.exe")), NATIVE / "earth_moon_mould"))
    p.add_argument("--splitter", type=Path)
    p.add_argument("--sample", type=int, default=100)
    p.add_argument("--seconds", type=float, default=6)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--workers", type=int, default=6)
    a = p.parse_args()
    with tempfile.TemporaryDirectory() as t:
        {"archive": recheck, "walks": walks, "finish": finish, "redraw": redraw, "cone": cone}[a.what](a, t)
