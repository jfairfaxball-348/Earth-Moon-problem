"""Literal biplanar local controls for zero-signature recolouring."""
import json
from pathlib import Path

import networkx as nx

source = Path(__file__).resolve().parent.parent / "2026-12-09-four-twin-support-profiles" / "triangle-free-control.json"
old = json.loads(source.read_text())
base = [set(map(tuple, p)) for p in old["pages"]]


def list_colourable(g, lists):
    def colour(d, todo):
        if not todo:
            return True
        avail = {v: lists[v] - {d[u] for u in g[v] if u in d} for v in todo}
        v = min(avail, key=lambda x: len(avail[x]))
        return any(colour(d | {v: c}, todo-{v}) for c in avail[v])
    return colour({}, set(g))


def check(T, a, phi, leaf_colours, wanted):
    P = [base[0].copy(), base[1].copy()]
    phi = dict(phi)
    for v, c in enumerate(leaf_colours, 12):
        P[0].add((a, v))
        phi[v] = c
    assert not P[0] & P[1]
    for page in P:
        planar, emb = nx.check_planarity(nx.Graph(page))
        assert planar
        emb.check_structure()
    G = nx.Graph(P[0] | P[1])
    assert all(G.degree[v] == 11 for v in T)
    assert G.degree[a] == 12 and set(G[a]) & T == T
    H = G.subgraph(T)
    X = G.subgraph(set(G)-T)
    assert set(phi) == set(X)
    allowed = set(range(11)) - {phi[v] for v in X[a]} - {phi[a]}
    assert allowed == wanted
    for c in allowed | {phi[a]}:
        word = phi | {a:c}
        assert all(word[u] != word[v] for u,v in X.edges)
        lists = {v: set(range(11)) - {word[u] for u in G[v] if u in X} for v in T}
        assert all(len(lists[v]) == H.degree[v] for v in T)
        assert not list_colourable(H, lists)
    print(f"{len(T)} contacts: {len(allowed)} alternate colour(s), all leave a bad list.")


ordinary = {v:v-4 for v in range(4,12)}
check({0,1}, 2, ordinary | {2:8,3:9}, [0], {10})
check({0,1,2}, 3, ordinary | {3:8}, [10], {9})
others = dict(zip([4,5,6,7,8,9,11], range(7)))
check({0,1,2,3}, 10, others | {10:7}, [0,1,2,3,4,5,6,10], {8,9})
