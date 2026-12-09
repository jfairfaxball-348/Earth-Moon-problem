import itertools
import json
from pathlib import Path

import networkx as nx

data = json.loads((Path(__file__).resolve().parents[3] / "validation" / "degree11_witness.json").read_text())
P = [nx.Graph(data[f"edges_part{i}"]) for i in (1, 2)]
G = nx.compose(*P)
assert min(dict(G.degree).values()) == 11
assert all(nx.check_planarity(h)[0] for h in P)
assert len(set(data["coloring"])) == 7
assert all(data["coloring"][a] != data["coloring"][b] for a, b in G.edges)
counts = [0, 0, 0, 0]
first = [None] * len(counts)
for x, d in sorted(G.degree):
    if d != 11:
        continue
    exterior = [h.subgraph(set(h) - {x}).copy() for h in P]
    for a, b in itertools.combinations(sorted(G[x]), 2):
        if G.has_edge(a, b):
            continue
        quot = [nx.contracted_nodes(h, a, b, self_loops=False) for h in exterior]
        if not all(nx.check_planarity(h)[0] for h in quot):
            continue
        direct = [
            h.has_edge(a, x) and h.has_edge(x, b) or nx.check_planarity(nx.compose(q, nx.Graph([(a, b)])))[0]
            for h, q in zip(P, exterior)
        ]
        paths = sum(h.has_edge(a, x) and h.has_edge(x, b) for h in P)
        case = (0 if all(direct) else 2) + paths
        counts[case] += 1
        if first[case] is None:
            first[case] = (x, a, b)
print(counts, first)
low = {x for x in G if G.degree[x] == 11}
pair_counts = [0, 0, 0]
pair_first = [None] * len(pair_counts)
for x, y in sorted(G.subgraph(low).edges):
    T = {x, y}
    exterior = [h.subgraph(set(h) - T).copy() for h in P]
    candidates = {p for v in T for p in itertools.combinations(sorted(set(G[v]) - T), 2)
                  if not G.has_edge(*p)}
    for a, b in sorted(candidates):
        small = [nx.contracted_nodes(q, a, b, self_loops=False) for q in exterior]
        if not all(nx.check_planarity(q)[0] for q in small):
            continue
        paths = sum(nx.has_path(h.subgraph(T | {a, b}), a, b) for h in P)
        pair_counts[paths] += 1
        if pair_first[paths] is None:
            pair_first[paths] = (x, y, a, b)
print(pair_counts, pair_first)
assert counts == [0, 0, 0, 0]
assert pair_counts == [0, 0, 1] and pair_first[2] == (0, 16, 34, 38)

# The page-zero tree gives the low root 11 neighbours. Page one is
# the triangular bipyramid, with apices 1 and 2, plus isolated sites.
tree = nx.Graph((0, a) for a in [1, 2, *range(6, 15)])
bipyramid = nx.complete_graph(range(1, 6))
bipyramid.remove_edge(1, 2)
assert tree.degree[0] == 11
assert all(nx.check_planarity(h)[0] for h in [tree, bipyramid])
assert not nx.check_planarity(nx.complete_graph(range(1, 6)))[0]  # adding the exterior chord
assert nx.check_planarity(nx.contracted_nodes(bipyramid, 1, 2, self_loops=False))[0]
colouring = [1, 0, 0, 1, 2, 3, *([0] * 9)]
joined = nx.compose(tree, bipyramid)
assert len(colouring) == 15 and all(colouring[a] != colouring[b] for a, b in joined.edges)
print("Exact quotients can succeed even without a planar added chord.")
