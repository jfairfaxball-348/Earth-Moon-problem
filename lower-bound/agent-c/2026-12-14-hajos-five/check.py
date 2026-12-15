"""Reconstruct the two full parents independently from their clique labels."""

from itertools import combinations
from pathlib import Path
import sys

import networkx as nx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-13-hajos-leaf"))
from leaf import (
    complete,
    first_join,
    frame,
    formula,
    get_seals,
    labels,
    pair,
    representatives,
    stream,
    verify,
    cone_check,
)


def deficit(g):
    return 6 * len(g) - 12 - g.size()


def arm(row):
    g, (r, a, p, q, t, x, b, c, mask) = row
    V = set(g)
    F = first_join(t)[1]
    Y = labels(mask)
    assert 0 <= t <= 7 and len(Y) == 10
    assert Y | set(range(19 - t)) == V
    assert {x, c} <= Y and b not in Y and x != c
    xb, xc, bc = pair(x, b), pair(x, c), pair(b, c)
    assert xb in F and xc not in F
    A = (F - {xb}) | (complete(Y) - {xc}) | {bc}
    e, m = pair(p, q), pair(r, a)
    assert e != m and {m, e} <= A and p < q and r != a
    assert A - {e, m} == set(g.edges)
    cuts = {(0, 1), (0, 2), xb, xc}
    assert not A & cuts
    return r, a, e, [(F, set(range(19 - t))), (A, V)], cuts


def build(g, values, arms):
    l, t, k, *f = values
    assert 0 <= l < len(arms) and 0 <= t < len(arms)
    r, a, e, L, holes = arms[l]
    y, b, edge, R, marks = arms[t]
    U, W = L[-1][1], R[-1][1]
    assert len(f) == len(set(f)) == len(W) and f[y] == r
    assert len(U & set(f)) == k and U | set(f) == set(g)

    def image(edge):
        i, j = edge
        return pair(f[i], f[j])

    assert e == image(edge)
    b = f[b]
    assert a != b and a != r and b != r
    R = [({image(z) for z in B}, {f[i] for i in V}) for B, V in R]
    M, N = pair(r, a), pair(r, b)
    H = (L[-1][0] - {M}) | (R[-1][0] - {N}) | {pair(a, b)}
    assert H - {e} == set(g.edges) and e in H
    assert not H & (holes | {image(z) for z in marks} | {M, N})
    return e, M, N, L + R


def seals(g, item):
    S = get_seals(g, 0)
    E = set(g.edges)
    for F, V in item[3]:
        missing = F - E
        assert len(missing) >= 2
        if len(missing) == 2:
            for m in missing:
                S[m].add(tuple(sorted(V - set(m))))
    return S


def read(source, rows):
    arms = [arm(row) for row in stream(source)]
    assert len(arms) == 11190
    return [(g, build(g, m, arms)) for g, m in stream(rows)]
