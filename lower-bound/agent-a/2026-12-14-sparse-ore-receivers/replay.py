#!/usr/bin/env python3
"""Independent standard-library checker for the literal sparse receivers."""
from itertools import combinations
import json
from pathlib import Path
import sys


def edge(a, b):
    return tuple(sorted((a, b)))


def rotation(n, edges, rot):
    assert len(rot) == n and all(len(q) == len(set(q)) for q in rot)
    darts = {(u, v) for u, row in enumerate(rot) for v in row}
    assert darts == {(u, v) for a, b in edges for u, v in ((a, b), (b, a))}
    left = set(range(n))
    while left:
        q = [min(left)]
        left.remove(q[0])
        for v in q:
            for u in rot[v]:
                if u in left:
                    left.remove(u)
                    q.append(u)
        if len(q) == 1:
            continue
        want = {(u, v) for u in q for v in rot[u]}
        m = len(want) // 2
        faces = 0
        while want:
            x, y = start = min(want)
            faces += 1
            while (x, y) in want:
                want.remove((x, y))
                x, y = y, rot[y][(rot[y].index(x) - 1) % len(rot[y])]
            assert (x, y) == start
        assert len(q) - m + faces == 2


def part(word, V):
    return frozenset(frozenset(u for u in V if word[u] == a)
                     for a in set(word[u] for u in V))


def proper(w, n, E):
    assert len(w) == n and set(w) <= set(range(9))
    assert all(w[u] != w[v] for u, v in E)


def check(path):
    d = json.loads(path.read_text())
    n = d['n']
    E = set(map(tuple, d['edges']))
    P = [set(map(tuple, p)) for p in d['pages']]
    assert n == 18 and len(E) == len(d['edges']) == 85
    assert all(0 <= u < v < n for u, v in E)
    assert len(P) == len(d['rot']) == 2 and not P[0] & P[1] and P[0] | P[1] == E
    for p, r in zip(P, d['rot']):
        rotation(n, p, r)
    proper(d['word9'], n, E)
    g = d['guard']
    ports = d['ports']
    s = d['ore_split_size']
    U = range(14)
    assert g == 14 and ports == [15, 16, 17] and s in (2, 3)
    assert d['private_apex'] == 13
    L = set(combinations(range(7), 2)) - {(0, 1)}
    R = set(combinations(range(7, 13), 2))
    W = {(int(v >= 7+s), v) for v in range(7, 13)}
    body = L | R | W | {(u, 13) for u in range(13)}
    assert len(body) == 54
    T = set(map(tuple, d['taps']))
    assert len(T) == 14 and {u for u, v in T} == set(U) and {v for u, v in T} == set(ports)
    assert E == body | {edge(g, u) for u in [*U, *ports]} | T
    for a, b in combinations(ports, 2):
        assert {x for x in range(n) if edge(x, a) in E and edge(x, b) in E} == {g}
    # L needs x,y to share a colour under six colours. Every vertex in R
    # then misses that colour, contradicting literal K6. Add the private
    # apex for rank eight; adding the guard forces rank nine.
    seen = set()
    for groups, w in d['port_words']:
        key = frozenset(map(frozenset, groups))
        assert key not in seen
        seen.add(key)
        assert set().union(*key) == set(ports) and sum(map(len, key)) == 3
        if len(key) == 1:
            # In this case all body vertices miss both the guard's hue
            # and the port hue by T; rank eight cannot fit in seven.
            assert w is None
        else:
            proper(w, n, E)
            assert part(w, ports) == key
    assert len(seen) == 5
    print(path.name, '18/85, exact nine, NAE on three carriers, page sizes', list(map(len, P)))


if __name__ == '__main__':
    for name in sys.argv[1:]:
        check(Path(name))
