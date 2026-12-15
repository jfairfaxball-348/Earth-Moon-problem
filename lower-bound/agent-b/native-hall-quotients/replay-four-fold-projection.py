"""Check the ten palette lifts and the complete 42-edge frozen-placement union."""
import json
from itertools import combinations, product
from pathlib import Path
import sys

import networkx as nx

src, proof = (json.loads(Path(f).read_text()) for f in sys.argv[1:])
d = src["new"]
n = d["n"]
E = set(map(tuple, d["edges"]))
P = [set(map(tuple, p)) for p in d["pages"]]
assert (n, len(E), [len(p) for p in P]) == (45, 232, [113, 119])
assert not P[0] & P[1] and P[0] | P[1] == E
def planar(edges):
    return nx.check_planarity(nx.Graph(sorted(edges)))[0]
assert all(map(planar, P))

def edge(u, v):
    return tuple(sorted((u, v)))

H = [d["map"][src["B"]["label_map"][u]] for u in [22,24,25,26,27,28,29,30]]
assert H == proof["H"] and len(set(H)) == 8
assert all(edge(u,v) in E for u,v in product(H, [11,21])) and (11,21) in E
def patterns(w=()):
    if len(w) == len(H):
        yield w
    else:
        for c in range(2 + max(w, default=-1)):
            if all(p != c or edge(H[i],H[len(w)]) not in E for i,p in enumerate(w)):
                yield from patterns(w + (c,))
W = set(patterns())
assert sorted(len(set(w)) for w in W) == [6]*5 + [7]*5 + [8]
assert set(map(tuple,proof["W"])) == {w for w in W if len(set(w)) < 8}

G = nx.Graph(sorted(E))
assert max(map(len,nx.find_cliques(G))) == 7
def creates_k8(a,b):
    # Since G is K8-free, such a clique must use the added edge.
    C = set(G[a]) & set(G[b])
    return len(C) >= 6 and any(len(q)>=6 for q in nx.find_cliques(G.subgraph(C)))

U = {e for e in combinations(range(n),2) if e not in E
     and not creates_k8(*e) and any(planar(p|{e}) for p in P)}
assert len(U) == 42 and U == set(map(tuple,proof["union"]))
assert len(proof["words"]) == len(proof["W"]) == 10
for pattern,w in zip(proof["W"],proof["words"]):
    assert len(w)==n and set(w)==set(range(9)) and [w[i] for i in H]==pattern
    assert all(w[a]!=w[b] for a,b in E|U)
print("45/232 [113+119]; all ten patterns extend across all 42 eligible edges.")
