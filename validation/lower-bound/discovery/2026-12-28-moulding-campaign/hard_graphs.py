#!/usr/bin/env python3
"""The library of hard critical graphs that the campaign's hard maps contain.

  build OUT [--sample N] [--seed S]   shrink N maps of archive.jsonl.xz to critical graphs, one per isomorphism class
  check [FILE]                        check every entry of critical.jsonl (or FILE) from the definitions

A graph here needs nine colours, loses that with any edge deleted (critical), splits into two planar layers and has
fractional chromatic number at most 8 (hard: no fractional argument shows that it needs nine).
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import json
import lzma
from multiprocessing import Pool
from pathlib import Path
import random
import sys
import warnings

import networkx as nx
from pysat.solvers import Cadical153

HERE = Path(__file__).resolve().parent
FIELDS = ("n", "m", "chi_f", "clique", "join", "seen", "roots", "map", "edges_part1", "edges_part2")
sys.path.insert(0, str(HERE.parents[3]))
from tools.fractional_chromatic import fractional_chromatic  # noqa: E402

warnings.filterwarnings("ignore", message="The hashes produced")


def archive():
    """The campaign's maps. Each layer is a string of letters, three per triangle: a is point 0, b is point 1, ..."""
    with lzma.open(HERE / "archive.jsonl.xz", "rt", encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def edges_of(layer):
    p = [ord(c) - 97 for c in layer]
    return {tuple(sorted(e)) for a, b, c in zip(p[::3], p[1::3], p[2::3]) for e in ((a, b), (b, c), (a, c))}


def colourable(g, k):
    names = {v: i for i, v in enumerate(g)}
    with Cadical153() as sat:
        for i in names.values():
            sat.add_clause([i * k + c + 1 for c in range(k)])
        for u, v in g.edges:
            for c in range(k):
                sat.add_clause([-(names[u] * k + c + 1), -(names[v] * k + c + 1)])
        for c, v in enumerate(max(nx.find_cliques(g), key=len)[:k]):  # colour names do not matter
            sat.add_clause([names[v] * k + c + 1])
        return sat.solve()


def shrink(g, rng, k=8):
    """Delete points, then edges, in random order, as long as k colours still do not suffice."""
    for v in rng.sample(sorted(g), len(g)):
        h = g.copy()
        h.remove_node(v)
        if not colourable(h, k):
            g = h
    for e in rng.sample(sorted(tuple(sorted(e)) for e in g.edges), g.number_of_edges()):
        h = g.copy()
        h.remove_edge(*e)
        if not colourable(h, k):
            g = h
    return g


def reduce(row):
    first, second = map(edges_of, row["layers"])
    g = shrink(nx.Graph(first | second), random.Random(row["hash"]))
    name = {v: i for i, v in enumerate(sorted(g))}
    kept = {tuple(sorted(e)) for e in g.edges}
    one, two = (sorted(sorted((name[a], name[b])) for a, b in part) for part in (kept & first, kept - first))
    return {"root": row["root"], "map": row["hash"], "n": len(g), "m": len(kept), "edges_part1": one, "edges_part2": two,
            "wl": nx.weisfeiler_lehman_graph_hash(g, iterations=5)}


def graph(row):
    return nx.Graph([tuple(e) for e in row["edges_part1"] + row["edges_part2"]])


def describe(row):
    g = graph(row)
    f = fractional_chromatic(row["n"], sorted(g.edges))
    return dict(row, chi_f=str(f["lower"]) if f["exact"] else None, clique=max(map(len, nx.find_cliques(g))),
                join=sorted(map(len, nx.connected_components(nx.complement(g)))))


def build(args):
    rows = [r for r in archive() if r["pool"] == "wander"]
    rows = random.Random(args.seed).sample(rows, args.sample)
    with Pool(args.workers) as pool:
        groups = defaultdict(list)
        for r in pool.imap_unordered(reduce, rows, 4):
            for c in groups[r["wl"]]:
                if nx.is_isomorphic(graph(c), graph(r)):
                    c["seen"] += 1
                    c["roots"] = sorted({*c["roots"], r["root"]})
                    break
            else:
                groups[r["wl"]].append(dict(r, seen=1, roots=[r["root"]]))
        found = pool.map(describe, [c for cs in groups.values() for c in cs], 4)
    found.sort(key=lambda r: (r["n"], r["m"], r["wl"]))
    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        for i, r in enumerate(found, 1):
            f.write(json.dumps({"id": f"hard-{i:04d}", **{x: r[x] for x in FIELDS}}, separators=(",", ":")) + "\n")
    print(f"{len(rows)} maps shrink to {len(found)} graphs")


def test(row):
    """Problems with one library entry, from the definitions."""
    first, second = ({tuple(e) for e in row[part]} for part in ("edges_part1", "edges_part2"))
    g, bad = nx.Graph(list(first | second)), []
    if first & second or len(first) + len(second) != row["m"] or sorted(g) != list(range(row["n"])):
        bad.append("points or edges")
    if not all(nx.check_planarity(nx.Graph(list(part)))[0] for part in (first, second)):
        bad.append("a layer is not planar")
    if colourable(g, 8) or not colourable(g, 9):
        bad.append("does not need exactly nine colours")
    for e in list(g.edges):
        h = g.copy()
        h.remove_edge(*e)
        if not colourable(h, 8):
            bad.append(f"not critical at {e}")
    f = fractional_chromatic(row["n"], sorted(g.edges))
    if not f["exact"] or str(f["lower"]) != row["chi_f"] or f["lower"] > 8:
        bad.append("fractional value")
    if sorted(map(len, nx.connected_components(nx.complement(g)))) != row["join"]:
        bad.append("join pieces")
    return row["id"], bad


def check(args):
    rows = [json.loads(x) for x in args.file.open(encoding="utf-8")]
    groups = defaultdict(list)
    for r in rows:
        g = graph(r)
        groups[nx.weisfeiler_lehman_graph_hash(g, iterations=5)].append(g)
    same = sum(nx.is_isomorphic(a, b) for gs in groups.values() for i, a in enumerate(gs) for b in gs[:i])
    with Pool(args.workers) as pool:
        bad = [x for x in pool.imap_unordered(test, rows, 4) if x[1]]
    print(f"{len(rows)} graphs, {len(bad)} with a problem, {same} isomorphic pairs")
    for line in bad[:20]:
        print("  ", line)
    print("points  graphs  not a join  edges      largest clique")
    for n in sorted({r["n"] for r in rows}):
        rs = [r for r in rows if r["n"] == n]
        print(f"{n:6d} {len(rs):7d} {sum(len(r['join']) == 1 for r in rs):11d}  {min(r['m'] for r in rs):3d}-{max(r['m'] for r in rs):3d}  "
              f"{dict(sorted(Counter(r['clique'] for r in rs).items()))}")
    print("fractional chromatic number:", dict(sorted(Counter(r["chi_f"] for r in rows).items(), key=lambda x: Fraction(x[0]))))
    sys.exit(bool(bad or same))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(required=True)
    b = s.add_parser("build")
    b.add_argument("out")
    b.add_argument("--sample", type=int, default=500)
    b.add_argument("--seed", type=int, default=1)
    b.set_defaults(run=build)
    c = s.add_parser("check")
    c.add_argument("file", nargs="?", type=Path, default=HERE / "critical.jsonl")
    c.set_defaults(run=check)
    for q in s.choices.values():
        q.add_argument("--workers", type=int, default=8)
    a = p.parse_args()
    a.run(a)
