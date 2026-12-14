#!/usr/bin/env python3
"""Exact integer relaxation for Vertex Squeeze II, no solver dependencies.
All low block trees are covered by the recurrences in PACKING.md.
The arithmetic does not assert that surviving parameter tuples are realizable.
"""
from functools import lru_cache
from math import comb


def partitions(n, k, minv=0):
    """Nondecreasing k-tuples of nonnegative integers summing to n."""
    if k == 0:
        if n == 0:
            yield ()
        return
    for x in range(minv, n // k + 1):
        for tail in partitions(n - x, k - 1, x):
            yield (x,) + tail


def turan_missing(k, r):
    # Minimum missing edges in a K_(r+1)-free k-vertex graph.
    if r == 0:
        return 0 if k == 0 else 10**9
    a, b = divmod(k, r)
    return (r - b) * comb(a, 2) + b * comb(a + 1, 2)


def bound(l, qs, j):
    """Upper bound on e(P), given l lows, high excesses qs, j high nonedges."""
    h = len(qs)

    def contacts(b, new):
        # A partial contact to a low K_b is <= q+2. Full contacts form a
        # K_(9-b)-free set; the total high nonedges bound its size.
        k = max(k for k in range(h + 1) if turan_missing(k, 8 - b) <= j)
        base = [min(new, b - 1, q + 2) for q in qs]
        return sum(base) + sum(sorted((new - v for v in base), reverse=True)[:k])

    # (order, internal edges, cap on all contacts, cap on new contacts)
    options = [(b, comb(b, 2), contacts(b, b), contacts(b, b - 1))
               for b in range(2, min(8, l) + 1)]
    options += [(b, b, h * b, h * (b - 1)) for b in range(5, l + 1, 2)]

    @lru_cache(None)
    def extra(x):
        if x == 0:
            return 0
        return max(e + c + extra(x - b + 1)
                   for b, e, _, c in options if b - 1 <= x)

    @lru_cache(None)
    def connected(x):
        if x == 1:
            return h
        return max(e + c + extra(x - b)
                   for b, e, c, _ in options if b <= x)

    @lru_cache(None)
    def forest(x):
        if x == 0:
            return 0
        return max(connected(y) + forest(x - y) for y in range(1, x + 1))

    return forest(l) + comb(h, 2) - j


def scan(p, s):
    assert p >= 3
    dmax = (10 * p - 67 + s) // 11
    need = (56 * p - 65 - s + 10) // 11
    best, survivors = -1, 0
    for h in range(min(p, dmax) + 1):
        for q in range(dmax - h + 1):
            for qs in partitions(q, h):
                for j in range(comb(h, 2) + 1):
                    cap = min(6 * p - 12, comb(p, 2), bound(p - h, qs, j)) - h - q
                    best = max(best, cap)
                    survivors += cap >= need
    return need, best, survivors


if __name__ == "__main__":
    print("s p required upper_bound surviving_relaxed_tuples")
    for s in (0, 1, 2, 3, 12, 13):
        for p in (12, 13, 14):
            ans = scan(p, s)
            print(s, p, *ans)
            if s <= 2 and p in (12, 13):
                assert ans[2] == 0
    for s in (0, 1):
        assert scan(12, s) == (56, 50, 0)
        assert scan(13, s) == (61, 59, 0)
    # Recompute the original p=2..10 gap using clique and planar caps.
    old = []
    for p in range(2, 11):
        cap = min(comb(p, 2), comb(p, 2) - turan_missing(p, 8),
                  6 * p - 12 if p >= 3 else 1)
        old.append(24 + 56 * p - 11 * cap)
    assert old == [125, 159, 182, 194, 195, 185, 164, 143, 111]
    print("original bounds p=2..10:", old)
