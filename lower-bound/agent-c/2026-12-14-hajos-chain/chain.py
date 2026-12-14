"""Reconstruct each four-join chain and verify its exclusion."""

import argparse
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path[:0] = [
    str(HERE.parent / name)
    for name in ("2026-12-13-hajos-leaf", "2026-12-13-hajos-parents")
]
from three import seam_of

from leaf import (
    complete,
    cone_check,
    connectivity,
    first_join,
    formula,
    frame,
    get_seals,
    labels,
    pair,
    representatives,
    stream,
    verify,
)

# Proof strategies. Each choice still has to produce a checked obstruction.
CONNECT = {26, 27, 28, 32, 33, 34, 39, 40, 86, 88, 574, 575, 578, 579}
FACES = {
    462,
    463,
    464,
    1286,
    1764,
    1765,
    1766,
    1767,
    1780,
    1781,
    1782,
    1784,
    1785,
    1788,
    1789,
    1790,
    1791,
    1794,
    1852,
    1876,
}
LEFT = 17424
RIGHT = 77


def records(census, table):
    lines = table.read_bytes().splitlines()
    assert len(lines) == LEFT + RIGHT

    @lru_cache(None)
    def read(i):
        raw, *values = lines[i].split()
        g = nx.from_graph6_bytes(raw)
        assert nx.to_graph6_bytes(g, header=False).strip() == raw
        return g, list(map(int, values))

    for g, (i, j, *phi) in stream(census):
        assert 0 <= i < LEFT and 0 <= j < RIGHT
        L, (x, b, r, a, d, l, Y, u, t) = read(i)
        R, (z, b1, r1, a1, c, s, V, Z, gap) = read(LEFT + j)
        assert 0 <= t <= 7 and len(set(phi)) == len(phi) == len(R)
        assert [phi[v] for v in (z, b1, r1, a1)] == [x, b, r, a]
        assert set(g) == set(L) | set(phi)
        W = set(L)
        F = first_join(t)[1]
        Y = labels(Y)
        assert len(Y) == 10 and W == set(range(19 - t)) | Y
        assert pair(u, d) in F and {u, l} <= Y and d not in Y and u != l
        U = (F - {pair(u, d)}) | (complete(Y) - {pair(u, l)}) | {pair(d, l)}
        V, Z = [{phi[v] for v in labels(k)} for k in (V, Z)]
        assert len(V) == len(Z) == 10
        e = tuple(sorted(phi[v] for v in labels(gap)))
        c, s = phi[c], phi[s]
        assert len(e) == 2 and set(e) <= Z - {r, s}
        assert {x, c} <= V and b not in V and len({x, b, c}) == 3
        assert {r, s} <= Z and a not in Z and len({r, a, s}) == 3
        xb, xc, f, rs, bc, br = (
            pair(x, b),
            pair(x, c),
            pair(r, a),
            pair(r, s),
            pair(b, c),
            pair(a, s),
        )
        assert xb in U and f in U - {xb} and f != bc
        assert set(L.edges) == U - {xb, f}
        A = (U - {xb}) | (complete(V) - {xc}) | {bc}
        H = (A - {f}) | (complete(Z) - {rs}) | {br}
        E = set(g.edges)
        assert H - {e} == E and e in A and e not in U
        assert {f, rs, xb, xc}.isdisjoint(H)
        assert E == set(L.edges) | {pair(phi[h], phi[k]) for h, k in R.edges}
        P = (U - {f}) | (complete(Z) - {rs}) | {br}
        supports = [(F, set(range(19 - t))), (U, W), (A, V | W), (P, W | Z)]
        if set(f) <= V:
            Q = (complete(V) - {f}) | (complete(Z) - {rs}) | {br}
            supports.append((Q, V | Z))
        extra = []
        for full, sites in supports:
            D = full - E
            assert len(D) >= 2
            if len(D) == 2:
                for h in D:
                    extra.append((h, tuple(sorted(sites - set(h)))))
        yield g, extra, Z


def equality(g, S, Z):
    # At equality, all exterior edges of tip 11 lie in the same layer.
    # A two-edge path then supplies 02 on a support omitting 11.
    missing = complete(Z) - set(g.edges)
    assert (17, 18) in missing and len(missing) == 2
    (gap,) = missing - {(17, 18)}
    tips = set(gap)
    assert 11 in tips and tips.isdisjoint({3, 4, 17, 18})
    assert {v for v in Z if set(g[v]) - Z} == tips | {3, 4}
    assert {0, 2} <= set(g[11]) - Z
    assert any(11 not in body for body in S[0, 2])


def jobs(census, table):
    data = list(records(census, table))
    assert len(data) == 1898
    ids = list(representatives([g for g, m, Z in data]))
    assert len(ids) == 251
    counts = Counter()
    for i in ids:
        g, extra, Z = data[i]
        S = get_seals(g, 0)
        for e, T in extra:
            S[e].add(T)
        d = 6 * len(g) - 12 - g.size()
        if d <= 1 and frame(g, S):
            counts["frame"] += 1
        elif i in (106, 108):
            assert d == 2
            equality(g, S, Z)
            counts["equality"] += 1
        elif i in CONNECT:
            assert d == 0
            yield f"connected-{i}", connectivity(g, S)
            counts["connected"] += 1
        elif i in FACES:
            assert d in (0, 1)
            yield f"faces-{i}", formula(g, S, 1)
            counts["faces"] += 1
        elif i in (1756, 1757):
            seam = seam_of(g, S)
            assert d == 3 and seam and len(seam) == 6
            for w in seam[2:4]:
                yield f"seam-{i}-{w}", formula(g, S, 1, seam, w)
            counts["seam"] += 1
        else:
            yield f"cuts-{i}", formula(g, S, 0)
            counts["cuts"] += 1
    assert counts == {
        "frame": 168,
        "equality": 2,
        "cuts": 45,
        "faces": 20,
        "connected": 14,
        "seam": 2,
    }
    print(counts)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("census", type=Path)
    parser.add_argument("table", type=Path)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    cone_check()
    verify(args, HERE / "chain.drat.json.gz", jobs(args.census, args.table))
