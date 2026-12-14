"""Replay a single nine-word for the chord/forest extension envelope."""
import itertools as it
import json
from pathlib import Path
import sys
import networkx as nx

from replay import rotations

def face_vertices(rot):
    left = {(u, v) for u, row in enumerate(rot) for v in row}
    while left:
        start = u, v = min(left)
        vertices = set()
        while (u, v) in left:
            left.remove((u, v))
            vertices.add(u)
            u, v = v, rot[v][(rot[v].index(u)-1) % len(rot[v])]
        assert (u, v) == start
        yield vertices

def planar(n, edges):
    if len(edges) > 3*n-6:
        return False
    graph = nx.Graph()
    graph.add_nodes_from(range(n))
    graph.add_edges_from(sorted(edges))
    return nx.check_planarity(graph)[0]

def main(path):
    d = json.loads(Path(path).read_text())
    n, w = d["n"], d["word9"]
    E = set(map(tuple, d["edges"]))
    P = [set(map(tuple, q)) for q in d["pages"]]
    assert d["status"] == "CONTROL" and n == 37 and len(E) == 205
    assert len(P) == 2 and P[0] | P[1] == E and not P[0] & P[1]
    assert all(0 <= a < b < n for a, b in E)
    assert len(w) == n and set(w) == set(range(9))
    U = set(map(tuple, d["union"]))
    absent = set(it.combinations(range(n), 2)) - E
    assert U <= absent and len(U) == 11
    assert all(w[a] != w[b] for a, b in U | E)
    table = {tuple(map(tuple, c["flip"])): c["rot"] for c in d["charts"]}
    assert len(table) == len(d["charts"]) == 24
    remaining = set(table)
    assert d["transfer_radius"] == 2
    counts, checks = [0]*3, [0]*3
    actual_union = set()
    face_max = 0
    large = set()
    for k in range(3):
        for flip in it.combinations(sorted(E), k):
            S = set(flip)
            T = [q ^ S for q in P]
            checks[k] += 1
            if any(T[h]-P[h] and not planar(n, T[h]) for h in (0, 1)):
                continue
            assert flip in remaining
            remaining.remove(flip)
            counts[k] += 1
            R = table[flip]
            assert len(R) == 2
            for q, rot in zip(T, R):
                G = nx.Graph()
                G.add_nodes_from(range(n))
                G.add_edges_from(q)
                assert nx.is_connected(G)
                rotations(q, rot, n)
                actual_union.update(z for z in absent if planar(n,q | {z}))
            for a, b in it.product(*(list(face_vertices(z)) for z in R)):
                face_max = max(face_max, len({w[v] for v in a | b}))
                if len(a | b) >= 8:
                    large.add(frozenset(a | b))
    assert counts == d["feasible"] == [1, 6, 17]
    assert checks == d["checks"] == [1, 205, 20910]
    assert not remaining and U == actual_union and face_max == 7
    assert sum(not any(a < b for b in large) for a in large) == 53
    print("24 charts, 11 individually drawable chords, one nine-word giving >=2 colours to every new vertex in the archived embeddings")

if __name__ == "__main__":
    main(sys.argv[1])
