#!/usr/bin/env python3
"""Exact integer verification of finite parity-base coefficients for clean fans."""
from itertools import product


def fan(degrees):
    k = len(degrees)
    assert k in (2, 3) and min(degrees) >= 4
    edges = set()
    def edge(x, y):
        assert x != y
        edges.add(tuple(sorted((x, y))))
    if k == 2:
        edge(0, 1)
        routes = [(0, 2, 3), (1, 2, 3)]
        n = 4
    else:
        edge(0, 1); edge(1, 2); edge(2, 0)
        routes = [(0, 3, 5), (1, 4, 3), (2, 5, 4)]
        n = 6
    for h, a, b in routes:
        edge(h, a); edge(h, b)
        inner = list(range(n, n + degrees[h] - (k + 1)))
        n += len(inner)
        path = [a] + inner + [b]
        for x, y in zip(path, path[1:]):
            edge(x, y)
        for x in inner:
            edge(h, x)
    d = [0] * n
    for a, b in edges:
        d[a] += 1; d[b] += 1
    assert d[:k] == list(degrees)
    return sorted(edges), d


def coefficient(edges, cap):
    # Multiply literal factors (X_a-X_b), dropping terms already above target.
    if min(cap) < 0 or sum(cap) != len(edges):
        return 0
    terms = {(0,) * len(cap): 1}
    for a, b in edges:
        nxt = {}
        for t, c in terms.items():
            for v, sign in ((a, 1), (b, -1)):
                if t[v] < cap[v]:
                    s = t[:v] + (t[v] + 1,) + t[v+1:]
                    nxt[s] = nxt.get(s, 0) + sign*c
        terms = {t: c for t, c in nxt.items() if c}
    return terms.get(tuple(cap), 0)


def main():
    edges, d = fan((4, 4))
    cap = [x-2+(i == 0) for i, x in enumerate(d)]
    assert abs(coefficient(edges, cap)) == 3
    print('double (4,4):', coefficient(edges, cap))
    expected = {(4,4,4):(0,6), (4,4,5):(1,1), (4,5,4):(1,1),
                (4,5,5):(1,1), (5,4,4):(1,1), (5,4,5):(2,1),
                (5,5,4):(1,1), (5,5,5):(1,2)}
    for ds in product((4,5), repeat=3):
        edges, d = fan(ds)
        j, magnitude = expected[ds]
        cap = [x-2+(i == 0)-(i == j) for i,x in enumerate(d)]
        c = coefficient(edges, cap)
        assert abs(c) == magnitude, (ds, j, c)
        print('triple', ds, 'j=', j, 'coefficient=', c)
    print('All parity bases verified.')


if __name__ == '__main__':
    main()
