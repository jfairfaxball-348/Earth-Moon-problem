"""Find the rows that hubs.py checks: Kuratowski rows for the gadget facts, and cuts for each graph.

usage: hub_search.py facts DIRECTORY [INDEX ...] [--seconds S]
       hub_search.py graph DIRECTORY NAME GRAPH.json [--gadgets I,J,...] [--seconds S] [--seed K]
       hub_search.py scan DIRECTORY GRAPH.json SIZE [--seconds S]

`facts` proves the facts in DIRECTORY/facts.json that have no rows yet, and trims the rows with
drat-trim. `graph` writes DIRECTORY/graph-NAME.json when the facts refute the graph on the chosen gadgets.
`scan` tries every set of SIZE gadgets, to find a small core. A run that ends with a split of the
contracted layers says nothing about the graph: the facts may be too weak.
"""

import argparse
import collections
import itertools
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import networkx as nx
from pysat.solvers import Cadical153

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools")]
import earth_moon_planar as planarity  # noqa: E402
import hubs  # noqa: E402
from hubs import ATOMS, HUBS, PRIVATES, Formula, fact_formula, pair  # noqa: E402


def gadgets_of(graph):
    """K4 twin classes over an octahedron whose shared vertices form a face, as hubs.py wants them."""
    classes = collections.defaultdict(list)
    for v in sorted(graph):
        classes[frozenset(graph[v]) | {v}].append(v)
    found = [(twins, sorted(around - set(twins))) for around, twins in classes.items() if len(twins) == 4 and len(around) == 10]
    shared = collections.Counter(v for _, board in found for v in board)
    out = []
    for twins, board in found:
        around = [v for v in board if shared[v] > 1]
        if len(around) != 3 or any(not graph.has_edge(a, b) for a, b in itertools.combinations(around, 2)):
            sys.exit(f"the shared vertices {around} of a gadget are not a face of its octahedron")
        opposite = [next(v for v in board if v != h and not graph.has_edge(v, h)) for h in around]
        out.append({"hubs": around, "privates": opposite, "twins": twins})
    return out


# --- Facts ------------------------------------------------------------------------------------------

class NotAFact(Exception):
    """Carries the edges of one layer of a split that meets every condition."""


def prove_fact(fact, seconds):
    """Kuratowski rows that refute the fact's formula, trimmed; None if time runs out."""
    n, edges, top, clauses = fact_formula(fact)
    at = {e: i for i, e in enumerate(edges, 1)}
    graph, rows = nx.Graph(edges), []
    solver = Cadical153(bootstrap_with=clauses + [[top, -top]])

    def add(row):
        rows.append(sorted(row))
        solver.add_clause([at[e] for e in row])
        solver.add_clause([-at[e] for e in row])

    # The two kinds of short row first: K5 and K3,3 subgraphs.
    for five in itertools.combinations(range(n), 5):
        if all(pair(*e) in at for e in itertools.combinations(five, 2)):
            add([pair(*e) for e in itertools.combinations(five, 2)])
    for a in itertools.combinations(range(n), 3):
        for b in itertools.combinations(sorted(set(graph[a[0]]) & set(graph[a[1]]) & set(graph[a[2]])), 3):
            if a < b:
                add([pair(u, v) for u in a for v in b])
    seen, start, turn = {tuple(r) for r in rows}, time.time(), 0
    while solver.solve():
        if time.time() - start > seconds:
            return None
        turn += 1
        true, planar = set(solver.get_model()[:len(edges)]), True
        for layer in ([e for e in edges if at[e] in true], [e for e in edges if at[e] not in true]):
            for row in planarity.kuratowski(n, layer, 8, 4, turn):
                planar, row = False, tuple(sorted(pair(*e) for e in row))
                if row not in seen:
                    seen.add(row)
                    add(row)
        if planar:
            raise NotAFact([e for e in edges if at[e] in true])
    return trim(top, clauses, rows, at)


def trim(top, clauses, rows, at, rounds=8):
    """Keep the rows in the core that drat-trim finds, until that stops helping."""
    with tempfile.TemporaryDirectory() as temporary:
        cnf, proof, core = (Path(temporary) / name for name in ("f.cnf", "f.drat", "f.core"))
        for _ in range(rounds):
            both = [c for row in rows for c in ([at[e] for e in row], [-at[e] for e in row])]
            every = clauses + both
            cnf.write_text(f"p cnf {top} {len(every)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in every))
            subprocess.run([hubs.tool("cadical", "EARTH_MOON_CADICAL"), "-q", cnf, proof], capture_output=True)
            subprocess.run([hubs.tool("drat-trim", "EARTH_MOON_DRAT_TRIM"), cnf, proof, "-c", core], capture_output=True)
            used = {frozenset(map(int, line.split()[:-1])) for line in core.read_text().splitlines()[1:]}
            left = [row for row, a, b in zip(rows, both[::2], both[1::2]) if frozenset(a) in used or frozenset(b) in used]
            if len(left) > 0.97 * len(rows):
                return left
            rows = left
    return rows


def pack(row):
    return " ".join(f"{u:x}{v:x}" for u, v in row)


# --- Graphs -----------------------------------------------------------------------------------------

class Search(Formula):
    """Hub-level search: solve the clauses, contract both layers, learn a cut from each nonplanar one."""

    def __init__(self, graph, gadgets, facts):
        super().__init__(graph, gadgets)
        for fact in facts:
            self.add_fact(fact)
        self.solver = Cadical153(bootstrap_with=self.clauses + [[self.top, -self.top]])
        self.cuts = []

    def contracted(self, c, true):
        """The layer with every part of a gadget contracted: {edge: the item that puts it there}."""
        on = lambda item: (self.literal(c, item) in true) or (item[0] == "x" and c == 2 and self.x[pair(*item[1:])] not in true)  # noqa: E731
        part, edges = {}, {}
        for i, g in enumerate(self.gadgets):
            home = {p: p for p in PRIVATES}
            for p, q in itertools.combinations(PRIVATES, 2):
                if on(("J", i, p, q)):
                    home = {r: min(home[p], home[q]) if home[r] in (home[p], home[q]) else home[r] for r in home}
            part.update({g["privates"][p - 3]: ("part", i, home[p]) for p in PRIVATES})
            for p in PRIVATES:
                for h in HUBS:
                    if on(("C", i, p, h)):
                        edges.setdefault(frozenset((("part", i, home[p]), g["hubs"][h])), ("C", i, p, h))
            # A part without privates, if some S atom is not explained by the parts above.
            for x in ((0, 1, 2), (0, 1), (0, 2), (1, 2)):
                if on(("S", i, *x)) and not any(all(on(("C", i, p, h)) for h in x) for p in PRIVATES):
                    edges.update({frozenset((("S", i), g["hubs"][h])): ("S", i, *x) for h in x})
                    break
        for u, v in self.free:
            if on(("x", u, v)):
                edges.setdefault(frozenset((part.get(u, u), part.get(v, v))), ("x", u, v))
        return edges

    def cut(self, c, row, edges, true):
        """The cut for a nonplanar set of contracted edges."""
        yes, no, used, small = set(), set(), collections.defaultdict(set), {}
        for e in row:
            item = edges[e]
            yes.add(item)
            if item[0] == "x":
                for v in item[1:]:
                    if v in self.owner:
                        used[self.owner[v]].add(self.gadgets[self.owner[v]]["privates"].index(v) + 3)
            elif item[0] == "C":
                used[item[1]].add(item[2])
            else:
                small[item[1]] = item[2:]
        for i, privates in used.items():
            groups = []
            for p in sorted(privates):
                for group in groups:
                    if self.atom[(i, c, "J", *pair(group[0], p))] in true:
                        yes.add(("J", i, group[0], p))
                        group.append(p)
                        break
                else:
                    groups.append([p])
            no |= {("J", i, *pair(a[0], b[0])) for a, b in itertools.combinations(groups, 2)}
            if i in small:
                no |= {("C", i, g[0], next(h for h in small[i] if self.atom[(i, c, "C", g[0], h)] not in true)) for g in groups}
        return {"true": sorted(map(list, yes), key=str), "false": sorted(map(list, no), key=str)}

    def run(self, seconds, seed=1):
        start, turn = time.time(), 0
        while self.solver.solve():
            if time.time() - start > seconds:
                return "UNKNOWN"
            turn += 1
            true, before = {v for v in self.solver.get_model() if v > 0}, len(self.cuts)
            for c in (1, 2):
                edges = self.contracted(c, true)
                names = sorted({v for e in edges for v in e}, key=str)
                at = {v: k for k, v in enumerate(names)}
                listed = [pair(*(at[v] for v in e)) for e in edges]
                for row in planarity.kuratowski(len(names), listed, 10, 4, seed * 1000003 + turn):
                    cut = self.cut(c, [frozenset((names[a], names[b])) for a, b in row], edges, true)
                    self.cuts.append(cut)
                    self.add_cut(cut)
                    for clause in self.clauses[-2:]:
                        self.solver.add_clause(clause)
            if len(self.cuts) == before:
                return "CONTRACTED SPLIT"
        return "REFUTED"


def shrink(graph, gadgets, facts, cuts):
    """Drop cuts one at a time while the formula stays unsatisfiable."""
    formula = Formula(graph, gadgets)
    for fact in facts:
        formula.add_fact(fact)
    with Cadical153(bootstrap_with=formula.clauses) as solver:
        chosen = {}
        for cut in cuts:
            formula.add_cut(cut)
            name = formula.new()
            chosen[name] = cut
            for clause in formula.clauses[-2:]:
                solver.add_clause([-name, *clause])
        need = list(chosen)
        assert not solver.solve(assumptions=need)
        need = [v for v in need if v in set(solver.get_core())]
        for v in list(need):
            if v in need and not solver.solve(assumptions=[w for w in need if w != v]):
                core = set(solver.get_core() or [])
                need = [w for w in need if w in core]
        return [chosen[v] for v in need]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    one = commands.add_parser("facts")
    one.add_argument("directory", type=Path)
    one.add_argument("index", type=int, nargs="*")
    two = commands.add_parser("graph")
    two.add_argument("directory", type=Path)
    two.add_argument("name")
    two.add_argument("graph", type=Path)
    two.add_argument("--gadgets")
    two.add_argument("--seed", type=int, default=1)
    three = commands.add_parser("scan")
    three.add_argument("directory", type=Path)
    three.add_argument("graph", type=Path)
    three.add_argument("size", type=int)
    for sub in (one, two, three):
        sub.add_argument("--seconds", type=float, default=300)
    a = parser.parse_args()
    listed = a.directory / "facts.json"
    facts = json.loads(listed.read_text())
    if a.command == "facts":
        for k in a.index or range(len(facts)):
            if "rows" not in facts[k]:
                start, rows = time.time(), prove_fact(facts[k], a.seconds)
                print(k, hubs.describe(facts[k]), "UNKNOWN" if rows is None else f"{len(rows)} rows", f"{time.time() - start:.0f}s", flush=True)
                if rows is not None:
                    # Read again first: other processes may be proving other facts.
                    now = json.loads(listed.read_text())
                    now[k]["rows"] = [pack(row) for row in rows]
                    listed.write_text(json.dumps(now, indent=0) + "\n")
        return
    data = json.loads(a.graph.read_text())
    graph = nx.Graph(data["edges"])
    gadgets = gadgets_of(graph)
    if a.command == "scan":
        verdicts = collections.defaultdict(list)
        for chosen in itertools.combinations(range(len(gadgets)), a.size):
            some = [gadgets[i] for i in chosen]
            vertices = {v for g in some for part in g.values() for v in part}
            verdicts[Search(graph.subgraph(vertices), some, facts).run(a.seconds)].append((len(vertices), chosen))
        for verdict, sets in verdicts.items():
            print(verdict, len(sets), "smallest", min(sets))
        return
    if a.gadgets:
        gadgets = [gadgets[int(i)] for i in a.gadgets.split(",")]
    vertices = {v for g in gadgets for part in g.values() for v in part}
    graph = graph.subgraph(vertices)
    search = Search(graph, gadgets, facts)
    start, verdict = time.time(), search.run(a.seconds, a.seed)
    print(a.name, f"{len(gadgets)} gadgets, {len(vertices)} vertices, {graph.number_of_edges()} edges:", verdict,
          f"{len(search.cuts)} cuts, {time.time() - start:.1f}s", flush=True)
    if verdict == "REFUTED":
        cuts = shrink(graph, gadgets, facts, search.cuts)
        record = {"graph": str(a.graph.resolve().relative_to(HERE)), "gadgets": gadgets, "cuts": cuts}
        (a.directory / f"graph-{a.name}.json").write_text(json.dumps(record) + "\n")
        print("   kept", len(cuts), "cuts")


if __name__ == "__main__":
    main()
