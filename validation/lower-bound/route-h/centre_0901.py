"""K3 v C4 v C5, the centre of candidate 0901, is not biplanar: a second check of centre_0901.cpp.

It reads the triangulations on 12 vertices, checks that they are all there, and for each one asks a SAT
solver for a five-cycle and two edges, all disjoint, whose removal makes the complement planar. Planarity
enters only through Kuratowski cuts, and NetworkX checks every cut. `--extra 1` lets the solver drop one
more edge. That is the positive control: the graph less one edge has splits, and the search finds them.

usage: centre_0901 list | centre_0901.py [PART PARTS] [--extra 1]
"""

import argparse
import collections
import itertools
import json
import sys
from pathlib import Path

import networkx as nx
from pysat.card import CardEnc
from pysat.solvers import Cadical153

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
import earth_moon_planar as planarity  # noqa: E402


def check_centre():
    """Vertices 0..11 of candidate 0901 induce K3 v C4 v C5, the complement of C5 + 2 K2 + 3 K1."""
    graph = nx.Graph(json.loads((HERE / "graphs" / "0901-94-545.json").read_text())["edges"])
    missing = nx.complement(graph.subgraph(range(12)))
    target = nx.disjoint_union_all([nx.cycle_graph(5), nx.path_graph(2), nx.path_graph(2), nx.empty_graph(3)])
    assert len(missing) == 12 and nx.is_isomorphic(missing, target)


def read_triangulations(lines):
    graphs, seen = [], collections.defaultdict(list)
    for line in lines:
        graph = nx.Graph((v, ord(c) - 97) for v, row in enumerate(line.strip().strip("|").split("|")) for c in row)
        assert len(graph) == 12 and graph.number_of_edges() == 30 and nx.check_planarity(graph)[0]
        key = tuple(sorted((len(graph[v]), *sorted(len(graph[w]) for w in graph[v])) for v in graph))
        assert not any(nx.is_isomorphic(graph, other) for other in seen[key]), "a triangulation is listed twice"
        seen[key].append(graph)
        graphs.append(graph)
    assert len(graphs) == 7595, "the number of triangulations on 12 vertices is 7595"
    return graphs


def second_layer(triangulation, extra):
    """The edges of a planar second layer, or None. Also the number of cuts."""
    edges = sorted(tuple(sorted(e)) for e in nx.complement(triangulation).edges)
    m, k = len(edges), len(edges) + 1
    cycle = dict(zip(edges, range(1, k)))
    single = dict(zip(edges, range(k, k + m)))
    spare = dict(zip(edges, range(k + m, k + 2 * m)))
    on = {v: 3 * m + 1 + v for v in range(12)}
    top, clauses = 3 * m + 12, []

    def count(encode, literals, bound):
        nonlocal top
        card = encode(literals, bound, top_id=top)
        top = max(top, card.nv)
        return card.clauses

    for v in range(12):
        around = [e for e in edges if v in e]
        clauses += [[-cycle[e], on[v]] for e in around] + [[-single[e], -on[v]] for e in around]
        clauses += [[-cycle[a], -cycle[b], -cycle[c]] for a, b, c in itertools.combinations(around, 3)]
        clauses += [[-on[v], *(cycle[e] for e in around if e != skip)] for skip in around] or [[-on[v]]]
        clauses += [[-single[a], -single[b]] for a, b in itertools.combinations(around, 2)]
    clauses += count(CardEnc.equals, list(cycle.values()), 5) + count(CardEnc.equals, list(single.values()), 2)
    clauses += count(CardEnc.equals, list(spare.values()), extra) if extra else [[-v] for v in spare.values()]
    cuts = 0
    with Cadical153(bootstrap_with=clauses) as solver:
        while solver.solve():
            true = set(v for v in solver.get_model() if v > 0)
            layer = [e for e in edges if not {cycle[e], single[e], spare[e]} & true]
            found = planarity.kuratowski(12, layer, 6, 3, cuts + 1)
            if not found:
                assert nx.check_planarity(nx.Graph(layer))[0]
                removed = nx.Graph(e for e in edges if {cycle[e], single[e]} & true)
                assert nx.is_isomorphic(removed, nx.disjoint_union_all([nx.cycle_graph(5), nx.path_graph(2), nx.path_graph(2)]))
                return layer, cuts
            for cut in found:
                assert set(cut) <= set(edges) and not nx.check_planarity(nx.Graph(cut))[0]
                solver.add_clause([x[e] for e in cut for x in (cycle, single, spare)])
                cuts += 1
    return None, cuts


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("part", type=int, nargs="?", default=0)
    parser.add_argument("parts", type=int, nargs="?", default=1)
    parser.add_argument("--extra", type=int, default=0)
    a = parser.parse_args()
    check_centre()
    graphs = read_triangulations(sys.stdin)
    done = splits = cuts = 0
    for graph in graphs[a.part::a.parts]:
        layer, used = second_layer(graph, a.extra)
        done, splits, cuts = done + 1, splits + (layer is not None), cuts + used
    print(f"part {a.part} of {a.parts}, {a.extra} extra edges dropped: {done} triangulations, {cuts} cuts, "
          f"{splits} with a planar second layer", flush=True)


if __name__ == "__main__":
    main()
