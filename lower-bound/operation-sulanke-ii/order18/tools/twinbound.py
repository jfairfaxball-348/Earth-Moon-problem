#!/usr/bin/env python3
"""Twin quotient of a candidate H and the bipartite-join Euler filter.

False twins of H (equal open neighbourhoods) are non-adjacent in H, so in
G = complement(H) they form cliques with equal closed neighbourhoods: G is a
clique blow-up of the quotient graph Q (classes i with sizes m_i, classes i, j
completely joined in G iff they are non-adjacent in H).

Filter (proved): for disjoint class sets X, Y, the edges of G between
U(X) = union of classes in X and U(Y) whose classes are joined in Q form a
bipartite subgraph B of G.  Each page restricted to B is planar bipartite, so
has at most 2|V(B)| - 4 edges when |V(B)| >= 3.  Hence
     e(B) = sum_{i in X, j in Y, ij in Q} m_i m_j <= 4 |V(B)| - 8.
Here V(B) is the set of vertices of B incident with an edge of B.
"""
import itertools
import sys
from collections import defaultdict

import networkx as nx


def twin_quotient(H):
    cls = defaultdict(list)
    for v in H:
        cls[frozenset(H[v])].append(v)
    classes = sorted(cls.values())
    k = len(classes)
    rep = {v: i for i, c in enumerate(classes) for v in c}
    # Q: classes joined in G  <=> non-adjacent in H (twins in different classes)
    Qadj = [[False] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            if i != j:
                Qadj[i][j] = not H.has_edge(classes[i][0], classes[j][0])
    return classes, Qadj


def best_bipartite_violation(classes, Qadj):
    """max over X, Y disjoint class sets of e(B) - (4|V(B)| - 8); returns (value, X, Y)."""
    k = len(classes)
    m = [len(c) for c in classes]
    best = (-10**9, None, None)
    for assign in itertools.product((0, 1, 2), repeat=k):
        X = [i for i in range(k) if assign[i] == 1]
        Y = [i for i in range(k) if assign[i] == 2]
        if not X or not Y:
            continue
        if assign[0] == 2:   # symmetry X <-> Y: first used class in X
            first = min(X + Y)
            if assign[first] != 1:
                continue
        eB = 0
        touched = set()
        for i in X:
            for j in Y:
                if Qadj[i][j]:
                    eB += m[i] * m[j]
                    touched.add(i)
                    touched.add(j)
        if not touched:
            continue
        nb = sum(m[i] for i in touched)
        val = eB - (4 * nb - 8)
        if val > best[0]:
            best = (val, X, Y)
    return best


if __name__ == '__main__':
    for line in open(sys.argv[1]):
        g6 = line.strip()
        H = nx.from_graph6_bytes(g6.encode())
        classes, Qadj = twin_quotient(H)
        val, X, Y = best_bipartite_violation(classes, Qadj)
        print(g6, len(classes), sorted(len(c) for c in classes), val, X, Y)
