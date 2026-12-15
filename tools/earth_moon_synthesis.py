"""Geometry-first synthesis of biplanar graphs that need more than K colours (CEGAR on colourings).

Each layer is a set of non-crossing straight segments on its own fixed point set, so any choice is
planar and every union of the two layers is biplanar by construction. A SAT solver chooses both
layers at once. Every K-colouring found so far adds the clause "some pair this colouring puts in one
class is an edge of the union", which any graph that needs K + 1 colours must satisfy. The loop:

    solve the synthesis formula -> candidate union -> look for a K-colouring
        found: add its clause (and a few more colourings of the same candidate) and solve again
        none (exact SAT says UNSAT): certify with the solver's evidence code (split, CNF, DRAT)
    the synthesis formula is UNSAT -> no union on these point sets needs K + 1 colours
        (relative to the optional degree restriction) -> new point sets, keeping every clause.

Colouring clauses refer only to union edges, so they stay valid on every geometry and accumulate.
Unlike local mutation, the search never stalls: each geometry ends in a candidate or an exhaustion.

Sources of point sets: random points (`random`), or straight-line (Tutte) drawings of a harvested
seed's two layers (`seed:ID`), which makes the seed's own union one of the candidates and searches
every pair of triangulations of those two point sets around it.

    python tools/earth_moon_synthesis.py run OUT --colours 8 --order 14 --seconds 600
    python tools/earth_moon_synthesis.py run OUT --colours 9 --source seed:S211 --seeds SEEDS.json

A certified K >= 9 result writes BREAKTHROUGH.json and stops; an exact UNSAT without a checked
proof writes UNCERTIFIED-*.json and stops. Neither is a claim until independently replayed.
"""

import argparse
import json
import os
from pathlib import Path
import random
import sys
import threading
import time

if __package__:
    from . import earth_moon_discovery as discovery
    from .fractional_chromatic import fractional_chromatic
else:  # run as a script
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from tools import earth_moon_discovery as discovery
    from tools.fractional_chromatic import fractional_chromatic

ENGINE = "synthesis-v1"
SIZE = 1 << 40


def now():
    return time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime())


# geometry ----------------------------------------------------------------------------------------

def orient(p, q, r):
    value = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    return (value > 0) - (value < 0)


def general_position(points):
    n = len(points)
    return all(orient(points[a], points[b], points[c]) != 0
               for a in range(n) for b in range(a + 1, n) for c in range(b + 1, n))


def random_points(n, rng):
    """n integer points in general position with a triangular convex hull (so triangulations have
    3n - 6 edges); the three hull vertices are random labels."""
    corners = rng.sample(range(n), 3)
    while True:
        points = [None] * n
        for label, xy in zip(corners, ((0, 0), (SIZE, 0), (SIZE // 2, SIZE))):
            points[label] = xy
        for v in range(n):
            if points[v] is None:
                while True:
                    x, y = rng.randrange(1, SIZE), rng.randrange(1, SIZE)
                    if y < 2 * x and y < 2 * (SIZE - x):
                        points[v] = (x, y)
                        break
        if general_position(points):
            return points


def tutte_points(n, faces, rng, rounds=4000):
    """Integer straight-line drawing of a triangulation (Tutte's barycentric embedding)."""
    outer = faces[0]
    adjacency = [set() for _ in range(n)]
    for a, b, c in faces:
        for u, v in ((a, b), (b, c), (a, c)):
            adjacency[u].add(v)
            adjacency[v].add(u)
    position = [[SIZE / 2, SIZE / 3] for _ in range(n)]
    for label, xy in zip(outer, ((0.0, 0.0), (float(SIZE), 0.0), (SIZE / 2, float(SIZE)))):
        position[label] = list(xy)
    inner = [v for v in range(n) if v not in outer]
    for _ in range(rounds):
        moved = 0.0
        for v in inner:
            x = sum(position[u][0] for u in adjacency[v]) / len(adjacency[v])
            y = sum(position[u][1] for u in adjacency[v]) / len(adjacency[v])
            moved = max(moved, abs(x - position[v][0]) + abs(y - position[v][1]))
            position[v] = [x, y]
        if moved < 1e-6:
            break
    points = [(int(round(x)), int(round(y))) for x, y in position]
    for attempt in range(50):
        if len(set(points)) == n and general_position(points):
            break
        points = [(x + rng.randint(-attempt, attempt), y + rng.randint(-attempt, attempt)) if v in inner else (x, y)
                  for v, (x, y) in enumerate(points)]
    else:
        return None
    return points


class Geometry:
    """All segments of one point set and the pairs that cross."""

    def __init__(self, points):
        self.points = points
        n = self.n = len(points)
        self.segments = [(u, v) for u in range(n) for v in range(u + 1, n)]
        self.index = {s: i for i, s in enumerate(self.segments)}
        sign = [[[0] * n for _ in range(n)] for _ in range(n)]
        for a in range(n):
            for b in range(n):
                if a != b:
                    row = sign[a][b]
                    for c in range(n):
                        if c != a and c != b:
                            row[c] = orient(points[a], points[b], points[c])
        self.crosses = [[] for _ in self.segments]
        for i, (a, b) in enumerate(self.segments):
            sab = sign[a][b]
            for j in range(i + 1, len(self.segments)):
                c, d = self.segments[j]
                if c in (a, b) or d in (a, b):
                    continue
                if sab[c] != sab[d] and sign[c][d][a] != sign[c][d][b]:
                    self.crosses[i].append(j)
                    self.crosses[j].append(i)

    def drawn(self, edges):
        """True when these edges are pairwise non-crossing on this point set."""
        chosen = {self.index[tuple(sorted(e))] for e in edges}
        return all(not (set(self.crosses[i]) & chosen) for i in chosen)


# the synthesis formula -------------------------------------------------------------------------

class Formula:
    """Incremental SAT formula: two triangulations of two fixed point sets, plus colouring clauses."""

    def __init__(self, geometries, min_degree=None, fold=None, colours=None):
        from pysat.card import CardEnc, EncType
        from pysat.solvers import Glucose4

        self.geometries = geometries
        self.n = n = geometries[0].n
        count = len(geometries[0].segments)
        self.count = count
        self.top = 2 * count
        self.solver = Glucose4()
        for layer, geometry in enumerate(geometries):
            for i, crossing in enumerate(geometry.crosses):
                me = self.var(layer, i)
                for j in crossing:
                    if j > i:
                        self.solver.add_clause([-me, -self.var(layer, j)])
                self.solver.add_clause([me] + [self.var(layer, j) for j in crossing])  # maximal: a triangulation
        self.union = {}  # y_uv <-> uv is an edge of the union
        for i, (u, v) in enumerate(geometries[0].segments):
            self.top += 1
            y = self.union[i] = self.top
            self.solver.add_clause([-y, self.var(0, i), self.var(1, i)])
            self.solver.add_clause([y, -self.var(0, i)])
            self.solver.add_clause([y, -self.var(1, i)])
        self.fold = None
        if fold:  # a (fold * colours : fold)-colouring of the union exists, so chi_f <= colours
            palette = fold * colours
            self.fold = {}
            for v in range(n):
                for c in range(palette):
                    self.top += 1
                    self.fold[v, c] = self.top
            for v in range(n):
                card = CardEnc.equals(lits=[self.fold[v, c] for c in range(palette)], bound=fold, top_id=self.top,
                                      encoding=EncType.seqcounter)
                self.top = max(self.top, card.nv)
                for clause in card.clauses:
                    self.solver.add_clause(clause)
            for i, (u, v) in enumerate(geometries[0].segments):
                for c in range(palette):
                    self.solver.add_clause([-self.union[i], -self.fold[u, c], -self.fold[v, c]])
            for c in range(fold):  # symmetry: vertex 0 takes the first `fold` colours
                self.solver.add_clause([self.fold[0, c]])
            self.palette = palette
        if min_degree:
            for v in range(n):
                lits = [self.union[geometries[0].index[tuple(sorted((u, v)))]] for u in range(n) if u != v]
                card = CardEnc.atleast(lits=lits, bound=min_degree, top_id=self.top, encoding=EncType.seqcounter)
                self.top = max(self.top, card.nv)
                for clause in card.clauses:
                    self.solver.add_clause(clause)

    def var(self, layer, i):
        return 1 + layer * self.count + i

    def forbid(self, colouring):
        """Clause: some pair in one colour class becomes an edge of the union."""
        index = self.geometries[0].index
        clause = []
        for u in range(self.n):
            for v in range(u + 1, self.n):
                if colouring[u] == colouring[v]:
                    i = index[(u, v)]
                    clause += [self.var(0, i), self.var(1, i)]
        self.solver.add_clause(clause)

    def block(self, edges):
        """Heuristic: the next union must contain an edge this one lacks (used after an UNKNOWN)."""
        present = {tuple(sorted(e)) for e in edges}
        index = self.geometries[0].index
        self.solver.add_clause([self.union[i] for (u, v), i in index.items() if (u, v) not in present])

    def exclude(self, edges):
        """Heuristic: no later union may contain all of these edges (a found core, as labelled)."""
        index = self.geometries[0].index
        self.solver.add_clause([-self.union[index[tuple(sorted(e))]] for e in edges])

    def literals(self, layers):
        """The full assignment of segment variables describing these two layers."""
        out = []
        for layer, geometry in enumerate(self.geometries):
            chosen = {geometry.index[tuple(sorted(e))] for e in layers[layer]}
            out += [self.var(layer, i) if i in chosen else -self.var(layer, i) for i in range(self.count)]
        return out

    def solve(self, seconds, assumptions=()):
        done = threading.Event()

        def watch():
            if not done.wait(seconds):
                self.solver.interrupt()

        timer = threading.Thread(target=watch, daemon=True)
        timer.start()
        try:
            result = self.solver.solve_limited(assumptions=list(assumptions), expect_interrupt=True)
        finally:
            done.set()
            timer.join()
            self.solver.clear_interrupt()
        if result is None:
            return "UNKNOWN", None
        if not result:
            return "UNSAT", None
        model = self.solver.get_model()
        self.last_fold = None
        if self.fold:
            self.last_fold = [[c for c in range(self.palette) if model[self.fold[v, c] - 1] > 0] for v in range(self.n)]
        layers = []
        for layer, geometry in enumerate(self.geometries):
            layers.append(sorted(geometry.segments[i] for i in range(self.count) if model[self.var(layer, i) - 1] > 0))
        return "SAT", layers

    def close(self):
        self.solver.delete()


# colouring --------------------------------------------------------------------------------------

def canonical(colouring):
    seen = {}
    return tuple(seen.setdefault(c, len(seen)) for c in colouring)


def colourings(n, edges, k, rng, tries, iterations, sat_seconds):
    """('COLOURABLE', [distinct colourings]) / ('UNSAT', []) / ('UNKNOWN', [])."""
    adjacency = [[] for _ in range(n)]
    for u, v in edges:
        adjacency[u].append(v)
        adjacency[v].append(u)
    graph = discovery.csr(n, adjacency) if discovery.NATIVE is not None else None
    found = {}
    start = discovery.dsatur(n, adjacency, k, graph)
    for attempt in range(tries):
        if attempt:
            start = [rng.randrange(k) for _ in range(n)]
        colouring, conflicts, _ = discovery.tabu_colour(n, adjacency, k, start, rng, iterations, graph)
        if conflicts == 0:
            assert all(colouring[u] != colouring[v] for u, v in edges)
            found.setdefault(canonical(colouring), list(colouring))
        elif not found:
            break  # tabu failed on its first try: ask SAT
    if found:
        return "COLOURABLE", list(found.values())
    verdict, colouring = discovery.sat_colour(n, edges, k, sat_seconds)
    if verdict == "SAT":
        assert all(colouring[u] != colouring[v] for u, v in edges)
        return "COLOURABLE", [colouring]
    return verdict, []


def core_hash(edges):
    import networkx as nx
    return nx.weisfeiler_lehman_graph_hash(nx.Graph([tuple(e) for e in edges]), iterations=4)


def minimal_core(n, edges, k, seconds=30.0, edge_seconds=120.0):
    """Subgraph that still needs k + 1 colours: vertex-minimal, then edges deleted greedily while SAT
    says UNSAT, within `edge_seconds` (an edge whose query times out is kept). The SAT answers here are
    unchecked, so the core only steers the search."""
    keep = list(range(n))
    degree = [0] * n
    for u, v in edges:
        degree[u] += 1
        degree[v] += 1
    for v in sorted(range(n), key=lambda x: degree[x]):
        trial = [u for u in keep if u != v]
        index = {u: i for i, u in enumerate(trial)}
        sub = [(index[x], index[y]) for x, y in edges if x in index and y in index]
        if discovery.sat_colour(len(trial), sub, k, seconds)[0] == "UNSAT":
            keep = trial
    inside = set(keep)
    core = [e for e in edges if e[0] in inside and e[1] in inside]
    index = {u: i for i, u in enumerate(sorted(inside))}
    stop = time.time() + edge_seconds
    for e in sorted(core, key=lambda x: -(degree[x[0]] + degree[x[1]])):
        if time.time() > stop:
            break
        trial = [x for x in core if x != e]
        sub = [(index[x], index[y]) for x, y in trial]
        if discovery.sat_colour(len(index), sub, k, min(seconds, 5.0))[0] == "UNSAT":
            core = trial
    return core


# the run ----------------------------------------------------------------------------------------

def geometry_pair(source, n, rng, seeds):
    """Two point sets, the order, the seed's completed layers (or None) and the seed's own edges (or None)."""
    if source == "random":
        return [Geometry(random_points(n, rng)), Geometry(random_points(n, rng))], n, None, None
    kind, _, name = source.partition(":")
    if kind != "seed":
        raise ValueError(f"unknown source {source}")
    seed = next(s for s in discovery.read_json(seeds)["seeds"] if s["id"] == name)
    m = seed["n"]
    geometries, preferred = [], []
    for layer in seed["layers"]:
        faces = sorted(tuple(sorted(f)) for f in discovery.complete_layer(m, [tuple(e) for e in layer], rng))
        points = tutte_points(m, faces, rng)
        if points is None:
            raise ValueError("could not draw the seed's layer in general position")
        geometry = Geometry(points)
        if not geometry.drawn([e for f in faces for e in ((f[0], f[1]), (f[1], f[2]), (f[0], f[2]))]):
            raise ValueError("the seed's drawing has crossings after rounding")
        geometries.append(geometry)
        preferred.append(sorted({tuple(sorted(e)) for f in faces for e in ((f[0], f[1]), (f[1], f[2]), (f[0], f[2]))}))
    known = sorted({tuple(sorted(e)) for layer in seed["layers"] for e in layer})
    return geometries, m, preferred, known


def run(out, colours, source, order, seconds, seed, seeds=None, min_degree=None, synth_seconds=120.0,
        sat_seconds=20.0, tries=4, checker=None, proof_seconds=600.0, max_certificates=50, geometry_seconds=60.0,
        keep_fraction=0.9, fold=None, exclude_seeds=True):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":  # below-normal priority, like the discovery workers
        import ctypes
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
    rng = random.Random(seed)
    checker = discovery.evidence.find_checker(checker)
    stop_paths = [out / "STOP", out / "BREAKTHROUGH.json"]
    deadline = time.time() + seconds
    clauses_by_order = {}  # every colouring found, per vertex count: valid on any geometry of that order
    counters = {"geometries": 0, "exhausted": 0, "rounds": 0, "colourings": 0, "synth_unknown": 0,
                "colour_unknown": 0, "certified": 0, "uncertified": 0}
    found = []
    seen = set()  # unions already certified (or tried): never certify the same graph twice
    cores_by_order = {}  # labelled cores of every certified graph, excluded from later unions
    began = time.time()

    def report(final=False, **extra):
        discovery.atomic_json(out / "progress.json", {
            "engine": ENGINE, "updated_utc": now(), "final": final, "colours": colours, "source": source,
            "order": order, "min_degree": min_degree, "fold": fold, "seed": seed,
            "seconds_used": round(time.time() - began, 1),
            **counters, "clauses": sum(len(c) for c in clauses_by_order.values()), "found": found, **extra})

    sources = [x if x == "random" or x.startswith("seed:") else f"seed:{x}" for x in source.split(",")]  # cycled
    skipped_in_a_row = 0
    discovery.atomic_json(out / "run.json", {"engine": ENGINE, "pid": os.getpid(), "started_utc": now(),
                                             "deadline_utc": time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime(deadline)),
                                             "colours": colours, "sources": sources, "order": order, "fold": fold,
                                             "min_degree": min_degree, "seed": seed})
    outcome = "DEADLINE"
    while time.time() < deadline and not any(p.exists() for p in stop_paths):
        source_now = sources[counters["geometries"] % len(sources)]
        try:
            geometries, n, preferred, known = geometry_pair(source_now, order, rng, seeds)
        except ValueError as problem:  # a seed that cannot be drawn: skip it
            counters["undrawable"] = counters.get("undrawable", 0) + 1
            counters["geometries"] += 1
            print(now(), source_now, "skipped:", problem, flush=True)
            skipped_in_a_row += 1
            if skipped_in_a_row >= len(sources):  # nothing usable: stop instead of spinning
                outcome = "NO_USABLE_SOURCE"
                break
            continue
        skipped_in_a_row = 0
        clauses = clauses_by_order.setdefault(n, [])
        cores = cores_by_order.setdefault(n, [])
        counters["geometries"] += 1
        formula = Formula(geometries, min_degree, fold, colours)
        for colouring in clauses:
            formula.forbid(colouring)
        for core in cores:
            formula.exclude(core)
        current = preferred  # large-neighbourhood search: pin part of the current pair, repair the rest
        keep = keep_fraction if current else 0.0
        sound = not cores
        if known and exclude_seeds:  # the seed is already known: every find must leave out one of its edges
            formula.exclude(known)
            sound = False
        geometry_deadline = min(deadline, time.time() + geometry_seconds)
        while time.time() < geometry_deadline and not any(p.exists() for p in stop_paths):
            pinned = []
            if current and keep > 0:
                pinned = [lit for lit in formula.literals(current) if rng.random() < keep]
            verdict, layers = formula.solve(min(synth_seconds, max(1.0, deadline - time.time())), pinned)
            if verdict == "UNKNOWN":
                counters["synth_unknown"] += 1
                if pinned:
                    keep = max(0.0, keep - 0.2)
                    continue
                break
            if verdict == "UNSAT":
                if pinned:  # nothing near the current pair: widen the neighbourhood
                    keep = max(0.0, keep - 0.2)
                    counters["widened"] = counters.get("widened", 0) + 1
                    continue
                counters["exhausted"] += 1
                break
            counters["rounds"] += 1
            current = layers
            if keep_fraction:
                keep = min(keep_fraction, keep + 0.05)
            union = sorted(set(layers[0]) | set(layers[1]))
            status, cols = colourings(n, union, colours, rng, tries, max(2000, 100 * n), sat_seconds)
            if status == "COLOURABLE":
                for colouring in cols:
                    formula.forbid(colouring)
                    clauses.append(colouring)
                counters["colourings"] += len(cols)
            elif status == "UNKNOWN":
                counters["colour_unknown"] += 1
                sound = False
                formula.block(union)
                discovery.atomic_json(out / f"hard-{counters['rounds']:06d}.json",
                                      {"num_vertices": n, "edges": union, "edges_part1": layers[0],
                                       "edges_part2": sorted(set(layers[1]) - set(layers[0])),
                                       "note": f"exact {colours}-colouring query timed out (UNKNOWN)"})
            elif tuple(union) in seen or len(found) >= max_certificates:
                counters["repeats"] = counters.get("repeats", 0) + 1
                formula.block(union)
                sound = False
            else:  # UNSAT: certify it
                seen.add(tuple(union))
                first = layers[0]
                second = sorted(set(layers[1]) - set(layers[0]))
                directory = out / "certificates" / f"{n}-{len(union)}-{counters['rounds']:06d}"
                result = discovery.certify(directory, n, first, second, colours, checker, proof_seconds)
                frac = fractional_chromatic(n, union)
                if formula.last_fold is not None:
                    folded = formula.last_fold
                    assert all(len(folded[v]) == fold for v in range(n))
                    assert all(not set(folded[u]) & set(folded[v]) for u, v in union)
                    discovery.atomic_json(directory / "fold-colouring.json",
                                          {"fold": fold, "palette": fold * colours, "colours": folded,
                                           "implies": f"chi_f <= {colours}"})
                entry = {"directory": str(directory), "status": result["status"], "n": n, "m": len(union),
                         "chi_f": str(frac["upper"]), "chi_f_exact": frac["exact"],
                         "beyond_fractional": frac["upper"] <= colours, "round": counters["rounds"],
                         "seconds": round(time.time() - began, 1)}
                found.append(entry)
                if result["status"] == "CERTIFIED":
                    counters["certified"] += 1
                    if colours >= 9:
                        discovery.atomic_json(out / "BREAKTHROUGH.json", dict(result, **entry))
                        (out / "STOP").write_text("breakthrough " + now() + "\n")
                        outcome = "BREAKTHROUGH"
                else:
                    counters["uncertified"] += 1
                    if colours >= 9:
                        discovery.atomic_json(out / f"UNCERTIFIED-{counters['rounds']:06d}.json", dict(result, **entry))
                        (out / "STOP").write_text("uncertified exact UNSAT " + now() + "\n")
                        outcome = "UNCERTIFIED"
                core = minimal_core(n, union, colours)
                entry["core_n"] = len({v for e in core for v in e})
                entry["core_m"] = len(core)
                entry["source"] = source_now
                entry["contains_seed"] = bool(known) and set(known) <= set(union)
                entry["core_wl_hash"] = core_hash(core)
                core_frac = fractional_chromatic(n, core)
                entry["core_chi_f"] = str(core_frac["upper"])
                entry["beyond_fractional"] = core_frac["upper"] <= colours
                found[-1] = entry
                cores.append(core)
                formula.exclude(core)  # look for a different obstruction, here and on later geometries
                sound = False
            if counters["rounds"] % 20 == 0:
                report(exhaustion_sound=sound)
        formula.close()
        report()
        if outcome in ("BREAKTHROUGH", "UNCERTIFIED"):
            break
    if any((out / "STOP").exists() for _ in [0]) and outcome == "DEADLINE":
        outcome = "STOPPED"
    report(final=True, outcome=outcome)
    return outcome


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("out")
    r.add_argument("--colours", type=int, default=9)
    r.add_argument("--source", default="random")
    r.add_argument("--order", type=int, default=20)
    r.add_argument("--seconds", type=float, default=600.0)
    r.add_argument("--seed", type=int, default=1)
    r.add_argument("--seeds")
    r.add_argument("--min-degree", type=int)
    r.add_argument("--synth-seconds", type=float, default=120.0)
    r.add_argument("--sat-seconds", type=float, default=20.0)
    r.add_argument("--tries", type=int, default=4)
    r.add_argument("--geometry-seconds", type=float, default=60.0)
    r.add_argument("--keep", type=float, default=0.9, help="share of the current pair pinned in each repair")
    r.add_argument("--keep-seeds", action="store_true", help="allow finds that contain the seed itself")
    r.add_argument("--fold", type=int, help="also require a (fold*K : fold)-colouring, so chi_f <= K (the hard control)")
    r.add_argument("--drat-trim")
    args = parser.parse_args(argv)
    outcome = run(args.out, args.colours, args.source, args.order, args.seconds, args.seed, args.seeds,
                  args.min_degree, args.synth_seconds, args.sat_seconds, args.tries, args.drat_trim,
                  geometry_seconds=args.geometry_seconds, keep_fraction=args.keep, fold=args.fold,
                  exclude_seeds=not args.keep_seeds)
    print(outcome)
    return 0


if __name__ == "__main__":
    sys.exit(main())
