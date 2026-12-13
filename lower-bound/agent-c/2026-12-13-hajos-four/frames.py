"""Check all pairs of adjacent frames and the possible continuations."""

import argparse
import sys
from itertools import combinations
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-13-hajos-parents"))
from three import complete, formula, get_seals

from proofs import verify

RED = [
    (0, 2),
    (0, 7),
    (0, 10),
    (0, 11),
    (1, 3),
    (1, 4),
    (1, 6),
    (1, 8),
    (1, 9),
    (2, 6),
    (2, 7),
    (2, 10),
    (3, 5),
    (3, 6),
    (3, 7),
    (3, 8),
    (3, 11),
    (4, 8),
    (4, 9),
    (5, 7),
    (5, 11),
    (6, 7),
    (6, 9),
    (6, 10),
    (6, 11),
    (7, 8),
    (7, 9),
    (8, 9),
    (10, 11),
]


def model(n, missing):
    g = nx.complete_graph(n)
    g.remove_edges_from(missing)
    assert set(g.edges) == complete(range(n)) - set(missing)
    return g


def frames(g):
    out = []
    for W in combinations(g, 10):
        gaps = complete(W) - set(g.edges)
        if len(gaps) == 2 and len(set.union(*map(set, gaps))) == 4:
            out.append((set(W), sorted(gaps)))
    return out


def isomorphic(g, h):
    phi = nx.vf2pp_isomorphism(g, h)
    if phi is None:
        return False
    assert set(phi.values()) == set(h) and len(phi) == len(h)
    assert {tuple(sorted((phi[i], phi[j]))) for i, j in g.edges} == set(h.edges)
    return True


def positive(g, base):
    # A literal embedding into the drawn 12-vertex example.
    sub = base if len(g) == 12 else base.subgraph(set(base) - {10})
    phi = nx.vf2pp_isomorphism(g, sub)
    assert phi and set(phi.values()) == set(sub)
    assert {tuple(sorted((phi[i], phi[j]))) for i, j in g.edges} == set(sub.edges)
    red = {(i, j) for i, j in g.edges if tuple(sorted((phi[i], phi[j]))) in RED}
    for edges in (red, set(g.edges) - red):
        h = nx.empty_graph(len(g))
        h.add_edges_from(edges)
        ok, rotation = nx.check_planarity(h)
        assert ok
        rotation.check_structure()
        assert {tuple(sorted(e)) for e in rotation.edges} == edges
    print(len(g), g.size(), "planar layers", len(red), g.size() - len(red))


def jobs():
    core = model(12, [(0, 1), (2, 8), (3, 10), (8, 10), (8, 11), (9, 10), (9, 11)])
    assert len(set(RED)) == len(RED) == 29 and set(RED) < set(core.edges)
    for k in range(5, 10):
        for kind, (f, h) in enumerate(
            [
                ((k, k + 1), (10, 11)),
                ((2, k), (10, 11)),
                ((2, k), (2, 10)),
                ((2, k), (3, 10)),
                ((2, 3), (2, 3)),
            ]
        ):
            if k == 9 and kind < 2:
                continue
            L = set(range(10))
            R = set(range(k)) | set(range(10, 20 - k))
            assert len(L & R) == k and set(f) <= L and set(h) <= R
            E = complete(L) - {(0, 1), f}
            F = complete(R) - {(0, 1), h}
            g = nx.empty_graph(20 - k)
            g.add_edges_from(sorted(E | F))
            assert set(g.subgraph(L).edges) == E and set(g.subgraph(R).edges) == F
            if k == 5 and kind != 0:
                continue  # drop shared tip, four-site theorem
            if g.size() > 6 * len(g) - 12:
                continue
            if k >= 8 and kind == 3:
                positive(g, core)
                if k == 9:
                    small = g
                    assert frames(g) == [(L, [(0, 1), f]), (R, [(0, 1), h])]
                continue
            if k == 9:
                if kind == 2:
                    assert complete([0, *range(3, 9)]) <= set(g.edges)
                    assert all(
                        g.has_edge(i, j) for i in [0, *range(3, 9)] for j in (2, 9, 10)
                    )
                else:
                    assert kind == 4 and set(nx.complement(g).edges) == {
                        (0, 1),
                        (2, 3),
                        (9, 10),
                    }
                continue
            yield f"pair-{k}-{kind}", formula(g, get_seals(g, 0), 1)
    assert [p for W, p in frames(core)] == [
        [(0, 1), (2, 8)],
        [(0, 1), (9, 11)],
        [(0, 1), (3, 10)],
    ]
    # One added cross-edge, up to interchanging the two wings.
    for i, j in [(8, 10), (8, 11), (9, 11)]:
        m = core.copy()
        m.add_edge(i, j)
        if i == 9:
            assert max(map(len, nx.find_cliques(m))) >= 9
        else:
            yield f"add-{i}-{j}", formula(m, get_seals(m, 0), 1)
    # A third frame with a nine-site overlap with the first,
    # using a fresh vertex. The first two already use eleven sites.
    types = []
    for retained, old in [((0, 1), (2, 9)), ((2, 9), (0, 1))]:
        for x in old:
            common = set(range(10)) - {x}
            for y in sorted(common - set(old) - set(retained)):
                m = small.copy()
                m.add_edges_from((11, i) for i in sorted(common - {y}))
                assert complete(common | {11}) - set(m.edges) == {retained, (y, 11)}
                if any(isomorphic(m, t) for t in types):
                    continue
                types.append(m)
                if isomorphic(m, core):
                    continue
                yield f"third-{len(types)}", formula(m, get_seals(m, 0), 1)
    assert len(types) == 6


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    verify(args, HERE / "frames.drat.json.gz", jobs())
