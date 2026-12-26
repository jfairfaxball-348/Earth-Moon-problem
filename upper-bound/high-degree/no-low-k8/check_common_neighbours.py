#!/usr/bin/env python3
"""At most two vertices of a biplanar graph are adjacent to all seven vertices of a K7.

    python3 check_common_neighbours.py [processes]        (a minute and a half with 4 processors, needs networkx)

Suppose that u1, u2 and u3 are adjacent to all vertices of a K7.  K7 and u1 form a K8, and drawings.splits() lists the ways to
split a K8 into two planar graphs.  For each of them and each choice of u1 we take all ways to split the seven edges at u2
(and at u3) between the layers such that both layers stay planar, and then all pairs of such ways.
As a control, u3 may also miss one or more vertices of the K7: the script prints how many edges u3 can have.
"""
import itertools
import multiprocessing
import os
import sys

import networkx as nx

from drawings import splits


def planar(edges):
    return nx.check_planarity(nx.Graph(edges))[0]


def star(v, mask):
    return [(v, q) for q in range(8) if mask >> q & 1]


def test(graph):
    layers = [list(graph.edges()), list(nx.complement(graph).edges())]
    assert len(layers[0]) + len(layers[1]) == 28
    good = []                                     # for each layer the sets that a new vertex can be joined to
    for edges in layers:
        sets = set()
        for m in range(256):
            if all((m & ~(1 << q)) in sets for q in range(8) if m >> q & 1) and planar(edges + star(8, m)):
                sets.add(m)
        good.append(sets)
    two, best = 0, -1
    for u1 in range(8):
        k7 = 255 & ~(1 << u1)
        full = [(m, k7 & ~m) for m in good[0] if not m >> u1 & 1 and (k7 & ~m) in good[1]]
        two += len(full)
        for size in range(7, best, -1):           # number of neighbours of u3 in the K7
            sets = [sum(1 << q for q in c) for c in itertools.combinations([q for q in range(8) if q != u1], size)]
            third = [(m, s & ~m) for s in sets for m in good[0] if m & ~s == 0 and (s & ~m) in good[1]]
            if any(planar(layers[0] + star(8, a) + star(9, c)) and planar(layers[1] + star(8, b) + star(9, d))
                   for a, b in full for c, d in third):
                best = size
                break
    return two, best


if __name__ == "__main__":
    graphs = splits()
    with multiprocessing.Pool(int(sys.argv[1]) if len(sys.argv) > 1 else os.cpu_count()) as pool:
        results = pool.map(test, graphs, chunksize=8)
    print(f"{len(graphs)} ways to split a K8")
    print(f"K7 and two vertices adjacent to all of it: {sum(r[0] for r in results)} ways")
    print(f"a third vertex has at most {max(r[1] for r in results)} neighbours in the K7")
