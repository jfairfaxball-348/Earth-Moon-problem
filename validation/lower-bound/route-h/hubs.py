"""Hub-triangle rules: proofs that graphs made of K4-over-octahedron gadgets are not biplanar.

A gadget is K4 joined to an octahedron, that is, K10 minus three disjoint edges. Local labels:
    0 1 2    hubs, a face of the octahedron, which other gadgets may share
    3 4 5    privates, k + 3 opposite k, in no other gadget
    6 7 8 9  twins, joined to each other and to 0..5, with no other neighbour
README.md, "Hub triangles", states the rules and proves that every clause below holds for every split.

usage: hubs.py check DIRECTORY [--keep PROOFS]

DIRECTORY holds facts.json and one file per graph. Each formula is rebuilt from those files, CaDiCaL
writes a proof, and drat-trim checks it. Nothing here depends on how the rows were found.
"""

import argparse
import itertools
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HUBS, PRIVATES, TWINS = (0, 1, 2), (3, 4, 5), (6, 7, 8, 9)
PART = PRIVATES + TWINS
GADGET = [(u, v) for u, v in itertools.combinations(range(10), 2) if (u, v) not in ((0, 3), (1, 4), (2, 5))]
# For one gadget and one layer L, with P = privates and twins:
#   J p q  p and q lie in one component of L[P]
#   C p h  the component of p in L[P] has an L-neighbour h
#   S X    some component of L[P] has L-neighbours at every hub in X
ATOMS = ([("J", p, q) for p, q in itertools.combinations(PRIVATES, 2)] + [("C", p, h) for p in PRIVATES for h in HUBS]
         + [("S", 0, 1), ("S", 0, 2), ("S", 1, 2), ("S", 0, 1, 2)])


def pair(u, v):
    return (u, v) if u < v else (v, u)


# --- Facts about one gadget -------------------------------------------------------------------------

def images(fact):
    """The fact under the six relabellings of the hubs and the exchange of the layers."""
    found = {}
    for order in itertools.permutations(range(3)):
        to = dict(zip(range(6), [*order, *(k + 3 for k in order)]))
        for swap in (False, True):
            layer = (lambda c: 3 - c) if swap else (lambda c: c)
            no = sorted([layer(c), kind, *([to[x[0]], to[x[1]]] if kind == "C" else sorted(to[v] for v in x))]
                        for c, kind, *x in fact.get("no", []))
            touch = sorted([layer(c), sorted(to[v] for v in x)] for c, x in fact.get("touch", []))
            edge = sorted([*pair(to[u], to[v]), layer(c)] for u, v, c in fact.get("edge", []))
            image = {"no": no, "touch": touch, "edge": edge}
            found[json.dumps(image)] = image
    return [found[key] for key in sorted(found)]


def fact_formula(fact):
    """The gadget plus one vertex 10, 11 per `touch` entry, and clauses for a split meeting every condition.

    Returns the number of vertices, the edges, and (variables, clauses) without the Kuratowski rows.
    Variable i is true when edge i is in layer 1.
    """
    touch = fact.get("touch", [])
    assert len({c for c, _ in touch}) == len(touch), "at most one outside part per layer"
    extra = [(o, 10 + k, c) for k, (c, x) in enumerate(touch) for o in x]
    edges = sorted(GADGET + [(o, y) for o, y, _ in extra])
    at = {e: i for i, e in enumerate(edges, 1)}
    top, clauses = len(edges), [[at[o, y] if c == 1 else -at[o, y]] for o, y, c in extra]
    clauses += [[at[u, v] if c == 1 else -at[u, v]] for u, v, c in fact.get("edge", [])]
    # Every condition is symmetric in the twins, so their layer bits may be ordered lexicographically.
    for a, b in zip(TWINS, TWINS[1:]):
        equal = []
        for w in range(10):
            if w not in (a, b):
                low, high = at[pair(a, w)], at[pair(b, w)]
                top += 1
                clauses += [[*equal, -low, high], [*equal, high, top], [*equal, -low, top]]
                equal = [-top]
    for c in (1, 2):
        no = [atom for d, *atom in fact.get("no", []) if d == c]
        if not no:
            continue
        sign = 1 if c == 1 else -1
        joined, contact = {}, {}
        for p, q in itertools.combinations(PART, 2):
            top += 1
            joined[p, q] = joined[q, p] = top
        for p in PART:
            for h in HUBS:
                top += 1
                contact[p, h] = top
        for u, v in GADGET:
            x = sign * at[u, v]
            if u in HUBS:
                clauses += [[-x, contact[v, u]]] if v in PART else []
                continue
            clauses.append([-x, joined[u, v]])
            for p in PART:
                if p not in (u, v):
                    clauses += [[-x, -joined[p, u], joined[p, v]], [-x, -joined[p, v], joined[p, u]]]
            for h in HUBS:
                clauses += [[-x, -contact[u, h], contact[v, h]], [-x, -contact[v, h], contact[u, h]]]
        for kind, *x in no:
            if kind == "J":
                clauses.append([-joined[tuple(x)]])
            elif kind == "C":
                clauses.append([-contact[tuple(x)]])
            else:
                clauses += [[-contact[p, h] for h in x] for p in PART]
    return 10 + len(touch), edges, top, clauses


def check_row(n, edges, row):
    """A Kuratowski row: edges of the graph that cannot all lie in one planar layer."""
    assert set(row) <= set(edges), "a row uses an edge that is not in the graph"
    assert not nx.check_planarity(nx.Graph(row))[0], "a row is planar"


# --- A graph with several gadgets -------------------------------------------------------------------

class Formula:
    """Clauses that hold for every split of the graph on the gadgets' vertices.

    `gadgets` lists {"hubs": 3, "privates": 3, "twins": 4 vertices}, privates[k] opposite hubs[k].
    Other edges of the graph between hubs and privates are free edges, one variable each, true in layer 1.
    """

    def __init__(self, graph, gadgets):
        self.graph, self.gadgets = graph, gadgets
        self.octahedra = [g["hubs"] + g["privates"] for g in gadgets]
        self.owner = {v: i for i, g in enumerate(gadgets) for v in g["privates"]}
        self.hubs = sorted({h for g in gadgets for h in g["hubs"]})
        self.check_gadgets()
        private = set(self.owner)
        inside = {pair(o[a], o[b]) for o in self.octahedra for a, b in GADGET if b < 6 and b > 2}
        self.free = sorted(e for e in {pair(u, v) for u, v in graph.edges(private | set(self.hubs))}
                           if set(e) <= private | set(self.hubs) and e not in inside)
        self.x = {e: i for i, e in enumerate(self.free, 1)}
        self.top, self.clauses = len(self.free), []
        self.atom = {(i, c, *a): self.new() for i in range(len(gadgets)) for c in (1, 2) for a in ATOMS}
        self.reach, self.touch = {}, {}
        if self.free:
            self.clauses.append([-1])  # exchange the layers if necessary
        self.laws()
        for i in range(len(gadgets)):
            for c in (1, 2):
                self.outside(i, c)

    def new(self):
        self.top += 1
        return self.top

    def check_gadgets(self):
        parts = [set(g["privates"]) | set(g["twins"]) for g in self.gadgets]
        assert sum(map(len, parts)) == len(set().union(*parts)) == 7 * len(parts), "gadgets share a private or twin"
        assert not set().union(*parts) & set(self.hubs), "a hub is a private or twin of another gadget"
        for g in self.gadgets:
            v = g["hubs"] + g["privates"] + g["twins"]
            assert len(set(v)) == 10 and all(self.graph.has_edge(v[a], v[b]) for a, b in GADGET), "not a gadget"

    def edge(self, c, u, v):
        x = self.x[pair(u, v)]
        return x if c == 1 else -x

    def laws(self):
        """J is an equivalence, joined privates have the same contacts, and contacts imply S."""
        for i in range(len(self.gadgets)):
            for c in (1, 2):
                a = lambda *atom: self.atom[(i, c, *atom)]  # noqa: E731
                for p in PRIVATES:
                    q, r = (v for v in PRIVATES if v != p)
                    self.clauses.append([-a("J", *pair(p, q)), -a("J", *pair(p, r)), a("J", q, r)])
                    self.clauses += [[-a("J", *pair(p, v)), -a("C", p, h), a("C", v, h)] for v in (q, r) for h in HUBS]
                    self.clauses += [[-a("C", p, h) for h in s] + [a("S", *s)] for kind, *s in ATOMS if kind == "S"]
                self.clauses += [[-a("S", 0, 1, 2), a("S", *s)] for s in ((0, 1), (0, 2), (1, 2))]

    def nodes(self, i):
        """What can lie outside gadget i: other privates, other hubs, and the part behind each true S atom."""
        others = [j for j in range(len(self.gadgets)) if j != i]
        return ([p for j in others for p in self.gadgets[j]["privates"]]
                + [h for h in self.hubs if h not in self.gadgets[i]["hubs"]]
                + [("S", j, *s) for j in others for kind, *s in ATOMS if kind == "S"])

    def links(self, i, c):
        """(literal, a, b): when the literal is true, layer c joins a and b, or the parts they stand for."""
        for u, v in self.free:
            yield self.edge(c, u, v), u, v
        for j, g in enumerate(self.gadgets):
            if j == i:
                continue
            for kind, *x in ATOMS:
                literal = self.atom[(j, c, kind, *x)]
                if kind == "J":
                    yield literal, g["privates"][x[0] - 3], g["privates"][x[1] - 3]
                elif kind == "C":
                    yield literal, g["privates"][x[0] - 3], g["hubs"][x[1]]
                else:
                    for h in x:
                        yield literal, ("S", j, *x), g["hubs"][h]

    def outside(self, i, c):
        """reach(v, k): the component of v in layer c minus gadget i has a layer-c neighbour at octahedron vertex k."""
        board = self.octahedra[i]
        for v in self.nodes(i):
            for k in range(6):
                self.reach[i, c, v, k] = self.new()
        r = lambda v, k: self.reach[i, c, v, k]  # noqa: E731
        for literal, a, b in self.links(i, c):
            if a in board and b in board:
                continue
            if a in board:
                a, b = b, a
            if b in board:
                self.clauses.append([-literal, r(a, board.index(b))])
            else:
                for k in range(6):
                    self.clauses += [[-literal, -r(a, k), r(b, k)], [-literal, -r(b, k), r(a, k)]]

    def touched(self, i, c, x):
        """A variable that is true when some component of layer c minus gadget i reaches all of x."""
        key = (i, c, tuple(x))
        if key not in self.touch:
            self.touch[key] = self.new()
            self.clauses += [[-self.reach[i, c, v, k] for k in x] + [self.touch[key]] for v in self.nodes(i)]
        return self.touch[key]

    def add_fact(self, fact):
        for image in images(fact):
            for i, g in enumerate(self.gadgets):
                clause = [self.atom[(i, *a)] for a in image["no"]]
                clause += [-self.touched(i, c, x) for c, x in image["touch"]]
                clause += [-self.edge(c, g["hubs"][u], g["hubs"][v]) for u, v, c in image["edge"]]
                self.clauses.append(clause)

    def literal(self, c, item):
        """The variable or literal saying that `item` holds in layer c."""
        if item[0] == "x":
            return self.edge(c, item[1], item[2])
        kind, i, *x = item
        return self.atom[(i, c, kind, *x)]

    def cut_graph(self, cut):
        """The nonplanar graph that a cut finds in the contracted layer, or an assertion failure."""
        group = {p: p for p in self.owner}
        for item in cut["true"]:
            if item[0] == "J":
                privates = self.gadgets[item[1]]["privates"]
                a, b = group[privates[item[2] - 3]], group[privates[item[3] - 3]]
                group = {p: a if q == b else q for p, q in group.items()}
        node = lambda v: ("part", group[v]) if v in self.owner else v  # noqa: E731
        edges, parts = set(), {}
        for item in cut["true"]:
            if item[0] == "x":
                assert pair(*item[1:]) in self.x, "not a free edge"
                edges.add((node(item[1]), node(item[2])))
                ends = [v for v in item[1:] if v in self.owner]
            elif item[0] == "C":
                g = self.gadgets[item[1]]
                edges.add((node(g["privates"][item[2] - 3]), g["hubs"][item[3]]))
                ends = [g["privates"][item[2] - 3]]
            elif item[0] == "S":
                edges.update((("S", item[1]), self.gadgets[item[1]]["hubs"][h]) for h in item[2:])
                assert ("S", item[1]) not in parts, "two S parts of one gadget"
                parts["S", item[1]] = item[2:]
                continue
            else:
                continue
            for v in ends:
                parts.setdefault(("used", self.owner[v]), set()).add(group[v])
        # Different vertices of the graph must be disjoint parts of the layer.
        apart, missing = set(), set()
        for item in cut["false"]:
            privates = self.gadgets[item[1]]["privates"]
            if item[0] == "J":
                apart.add(frozenset(group[privates[p - 3]] for p in item[2:]))
            else:
                assert item[0] == "C"
                missing.add((item[1], group[privates[item[2] - 3]], item[3]))
        for (kind, i), used in parts.items():
            if kind == "used":
                assert all(frozenset(two) in apart for two in itertools.combinations(used, 2)), "parts may coincide"
                if ("S", i) in parts:
                    assert all(any((i, part, h) in missing for h in parts["S", i]) for part in used), "parts may coincide"
        graph = nx.Graph(edges)
        assert not nx.check_planarity(graph)[0], "a cut is planar"
        return graph

    def add_cut(self, cut):
        self.cut_graph(cut)
        for c in (1, 2):
            self.clauses.append([-self.literal(c, item) for item in cut["true"]]
                                + [self.literal(c, item) for item in cut["false"]])

    def truth(self, layer):
        """The value of every variable for a real split, given as {edge: 1 or 2}. Used by hub_controls.py."""
        true = {i for e, i in self.x.items() if layer[e] == 1}
        parts = {}
        for c in (1, 2):
            whole = nx.Graph(e for e, d in layer.items() if d == c)
            whole.add_nodes_from(self.graph)
            for i, g in enumerate(self.gadgets):
                for part in nx.connected_components(whole.subgraph(g["privates"] + g["twins"])):
                    contact = {h for h in HUBS if any(whole.has_edge(g["hubs"][h], v) for v in part)}
                    inside = {p for p in PRIVATES if g["privates"][p - 3] in part}
                    for a in ATOMS:
                        if ((a[0] == "J" and inside >= set(a[1:])) or (a[0] == "S" and contact >= set(a[1:]))
                                or (a[0] == "C" and a[1] in inside and a[2] in contact)):
                            true.add(self.atom[(i, c, *a)])
                            if a[0] == "S":
                                parts[c, ("S", i, *a[1:])] = min(part)
            for i, g in enumerate(self.gadgets):
                rest = whole.subgraph(set(self.graph) - set(self.octahedra[i]) - set(g["twins"]))
                for part in nx.connected_components(rest):
                    contact = {k for k, o in enumerate(self.octahedra[i]) if any(whole.has_edge(o, v) for v in part)}
                    true.update(self.reach[i, c, v, k] for v in self.nodes(i) for k in contact
                                if (parts.get((c, v)) if isinstance(v, tuple) else v) in part)
                    true.update(t for (j, d, x), t in self.touch.items() if (j, d) == (i, c) and contact >= set(x))
        return true


# --- Proofs -----------------------------------------------------------------------------------------

def tool(name, variable):
    built = ROOT / "artifacts" / "tmp" / "native" / "bin" / name
    found = os.environ.get(variable) or (built if built.is_file() else shutil.which(name))
    if not found:
        sys.exit(f"{name} not found: run scripts/cloud_setup.sh or set {variable}")
    return str(found)


def refute(top, clauses, folder, name):
    """Write the formula, let CaDiCaL prove it unsatisfiable, and let drat-trim check the proof."""
    folder = Path(folder)
    cnf, proof = folder / f"{name}.cnf", folder / f"{name}.drat"
    cnf.write_text(f"p cnf {top} {len(clauses)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in clauses))
    subprocess.run([tool("cadical", "EARTH_MOON_CADICAL"), "-q", cnf, proof], capture_output=True)
    checked = subprocess.run([tool("drat-trim", "EARTH_MOON_DRAT_TRIM"), cnf, proof, "-t", "600"],
                             capture_output=True, text=True)
    if "s VERIFIED" not in checked.stdout:
        sys.exit(f"{name}: drat-trim did not accept the proof")
    return proof.stat().st_size


def unpack(row):
    """'01 2a' stands for the edges 0-1 and 2-10."""
    return [tuple(int(v, 16) for v in e) for e in row.split()]


def check(directory, keep=None):
    directory = Path(directory)
    facts = json.loads((directory / "facts.json").read_text())
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(keep or temporary)
        folder.mkdir(parents=True, exist_ok=True)
        for k, fact in enumerate(facts):
            if fact.get("reason") == "K9":
                # Outside parts that touch two vertices act as edges, and the two layers then cover K9.
                whole = nx.Graph(GADGET + [tuple(x) for _, x in fact["touch"] if len(x) == 2])
                assert max(map(len, nx.find_cliques(whole))) >= 9, "no K9"
                print(f"fact {k:2d} holds: {describe(fact)} [K9 is not biplanar]", flush=True)
                continue
            n, edges, top, clauses = fact_formula(fact)
            rows = [unpack(row) for row in fact["rows"]]
            at = {e: i for i, e in enumerate(edges, 1)}
            for row in rows:
                check_row(n, edges, row)
                clauses += [[at[e] for e in row], [-at[e] for e in row]]
            size = refute(top, clauses, folder, f"fact-{k:02d}")
            print(f"fact {k:2d} holds: {describe(fact)} [{len(rows)} rows, {size // 1000} KB proof]", flush=True)
        for path in sorted(directory.glob("graph-*.json")):
            record = json.loads(path.read_text())
            data = json.loads((HERE / record["graph"]).read_text())
            formula = Formula(nx.Graph(data["edges"]), record["gadgets"])
            for fact in facts:
                formula.add_fact(fact)
            for cut in record["cuts"]:
                formula.add_cut(cut)
            refute(formula.top, formula.clauses, folder, path.stem)
            used = {v for g in record["gadgets"] for part in g.values() for v in part}
            print(f"{path.stem}: NOT_BIPLANAR. {len(record['gadgets'])} gadgets on {len(used)} of its "
                  f"{data['num_vertices']} vertices, {len(formula.clauses)} clauses, {len(record['cuts'])} cuts", flush=True)


def describe(fact):
    words = [f"{kind}{''.join(map(str, x))} fails in layer {c}" for c, kind, *x in fact.get("no", [])]
    words += [f"outside touches {''.join(map(str, x))} in layer {c}" for c, x in fact.get("touch", [])]
    words += [f"hub edge {u}{v} is in layer {c}" for u, v, c in fact.get("edge", [])]
    return "never both: " * (len(words) == 2) + "never all: " * (len(words) > 2) + "; ".join(words)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["check"])
    parser.add_argument("directory")
    parser.add_argument("--keep", help="write the formulas and proofs here")
    arguments = parser.parse_args()
    check(arguments.directory, arguments.keep)
