"""Check the four-site example and the obstruction when one support is a frame."""

import sys
from itertools import combinations

import networkx as nx

from two import HERE, complete, pair

sys.path.insert(0, str(HERE.parents[2] / "upper-bound" / "agent-4"))
from check_small_biplanar_obstructions import next_order


def positive_control():
    # Common gap 01, hinges 2 and 3. Swap both pairs for the other private clique.
    cores = [
        [
            (0, 2),
            (0, 4),
            (0, 5),
            (0, 6),
            (0, 7),
            (0, 8),
            (2, 8),
            (2, 3),
            (3, 8),
            (2, 4),
            (3, 4),
            (4, 5),
            (4, 6),
            (4, 7),
            (5, 6),
            (6, 7),
            (3, 7),
            (7, 8),
        ],
        [
            (1, 2),
            (1, 4),
            (4, 8),
            (1, 5),
            (2, 5),
            (3, 5),
            (5, 7),
            (5, 8),
            (1, 6),
            (2, 6),
            (3, 6),
            (6, 8),
            (1, 7),
            (2, 7),
            (1, 8),
        ],
    ]
    swap = {0: 1, 1: 0, 2: 3, 3: 2, **{i: i + 5 for i in range(4, 9)}}
    layers = []
    for core in cores:
        layer = set(core) | {pair(swap[x], swap[y]) for x, y in core}
        graph = nx.Graph(sorted(layer))
        planar, rotation = nx.check_planarity(graph)
        assert planar and set(graph) == set(range(14))
        rotation.check_structure()
        assert {pair(u, v) for u, v in rotation.edges} == layer
        layers.append(layer)
    a, b = layers
    target = (complete(range(9)) | complete([0, 1, 2, 3, *range(9, 14)])) - {(0, 1)}
    assert not a & b and a | b == target
    print(
        "two nine-site supports, common gap, four shared sites:",
        len(a),
        len(b),
        "planar",
    )


def frame():
    ts = [nx.complete_graph(4)]
    for expected in [1, 2, 5, 14, 50]:
        ts = next_order(ts)
        assert len(ts) == expected
    count = 0
    for t in ts:
        for x in t:
            if t.degree[x] != 7:
                continue
            body = set(t) - {x}
            (z,) = body - set(t[x])
            for w in body - {z}:
                if not t.has_edge(w, z):
                    continue
                for p, q in combinations(sorted(body - {z, w}), 2):
                    if t.has_edge(p, q):
                        continue
                    h = nx.complement(t.subgraph(body))
                    h.remove_edge(p, q)
                    h.add_edge(w, z)
                    # Label x now denotes the other layer's active apex.
                    h.add_edges_from((x, i) for i in body - {z})
                    assert len(h) == 9 and h.size() == 21
                    count += 1
                    assert not nx.check_planarity(h)[0]
    assert count == 1084
    print("frame against nine-site support:", count, "complements nonplanar")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    positive_control()
    frame()
