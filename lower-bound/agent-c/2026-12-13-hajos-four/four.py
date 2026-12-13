"""Replay the four-join calculation with sides using two and one joins."""

import argparse
import sys
from collections import Counter
from itertools import combinations, pairwise
from pathlib import Path

import networkx as nx

from proofs import verify

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "2026-12-13-hajos-parents"))
from three import (
    complete,
    cone_check,
    first_join,
    formula,
    get_seals,
    pair,
    representatives,
    seam_of,
    twin_classes,
)

# Strategy choices only. Each must produce a verified proof or meet a checked lemma.
TRIANGLES = {
    0,
    4,
    5,
    14,
    28,
    30,
    36,
    37,
    42,
    43,
    44,
    60,
    62,
    68,
    69,
    70,
    74,
    75,
    356,
    376,
    386,
    566,
    576,
    598,
    604,
    605,
    606,
    622,
    626,
    700,
    701,
    716,
    717,
    730,
    731,
    770,
    780,
    781,
    782,
    783,
    796,
    797,
    798,
    799,
    812,
    816,
    817,
    818,
    819,
    832,
    833,
    1332,
    1844,
    1845,
    1858,
    1862,
    1863,
    1864,
    1865,
    1878,
    1879,
    1880,
    1881,
    1998,
    1999,
    2006,
    2007,
    2008,
    2018,
    2019,
    2020,
    2034,
    2035,
    2036,
    2060,
    2061,
    2062,
    2063,
    2092,
    2152,
    2153,
    2154,
    2155,
    2517,
    3921,
    3925,
    3932,
    3940,
    3948,
    3952,
    3968,
}
CONNECTED = {
    1392,
    1394,
    1400,
    1402,
    1416,
    1418,
    1420,
    1422,
    1452,
    1454,
    1460,
    1462,
    1478,
    1480,
    1482,
    1526,
    1532,
    1550,
    1552,
    1554,
    1592,
    1594,
    1608,
    1612,
    1617,
    1628,
    1640,
    2037,
    3936,
    3972,
} | {1476}
FOUR_CONTACTS = {1409, 1468, 1469, 1540}

# A short derivation in the graph with one edge added. At each fork
# add one of two incident gaps whose opposite tips are adjacent.
SHORT = {
    1408: (0, 2, 5, (0, 2, 17, (1, 6, 18))),
    1600: (0, 5, 2, (0, 5, 17, (11, 12, 18))),
    1632: (0, 1, 2, (0, 1, 17, (11, 12, 18))),
    2188: (0, 2, 1, (5, 6, 11, (5, 6, 12))),
}


def shortcut(g, e, rule):
    h = g.copy()
    h.add_edge(*e)
    while rule:
        x, a, b, *child = rule
        assert len({x, a, b}) == 3 and h.has_edge(a, b)
        assert not h.has_edge(x, a) and not h.has_edge(x, b)
        k = h.copy()
        k.add_edge(x, a)
        assert max(map(len, nx.find_cliques(k))) >= 10
        h.add_edge(x, b)
        rule = child[0] if child else ()
    assert max(map(len, nx.find_cliques(h))) >= 10


def rows(path):
    for line in path.read_bytes().splitlines():
        raw, *m = line.split()
        g = nx.from_graph6_bytes(raw)
        assert nx.to_graph6_bytes(g, header=False).strip() == raw
        p, q, t, u, k, x, b, c, mask, r, a, s, *f = map(int, m)
        assert 0 <= t <= 7 and 0 <= u <= 7
        V = set(g)
        W = set(range(19 - t))
        Y = {i for i in V if mask >> i & 1}
        assert mask == sum(1 << i for i in Y) and len(Y) == 10
        assert len(set(f)) == len(f) == 19 - u
        F = first_join(t)[1]
        R = {pair(f[i], f[j]) for i, j in first_join(u)[1]}
        D = pair(x, b)
        assert D in F and {x, c} <= Y and x != c and b not in Y
        L = (F - {D}) | (complete(Y) - {pair(x, c)}) | {pair(b, c)}
        assert V == (W | Y | set(f)) and len((W | Y) & set(f)) == k
        e = (p, q)
        A = pair(r, a)
        B = pair(r, s)
        assert len({r, a, s}) == 3 and e in L & R and A in L and B in R
        actual = ((L - {A}) | (R - {B}) | {pair(a, s)}) - {e}
        assert actual == set(g.edges) and {A, B, e}.isdisjoint(actual)
        data = []
        for full, sites in [(F, W), (L, W | Y), (R, set(f))]:
            gaps = full - actual
            assert len(gaps) >= 2
            if len(gaps) == 2:
                data.extend((z, tuple(sorted(sites - set(z)))) for z in sorted(gaps))
        yield g, e, data


def support_graph(g, S):
    # Four contacts on a 10-site frame. The six interior sites have no exterior edges.
    x, c, w, z = 0, 2, 3, 4
    U = set(range(11, 17))
    B = U | {x, c, w, z}
    E = set(g.edges)
    assert B <= set(g) and complete(B) - E == {(0, 2), (11, 12)}
    assert all(set(g[v]) <= B for v in U)
    A = set(g) - U
    assert len(g) == 23 and 6 * len(A) - 12 - g.subgraph(A).size() <= 5
    assert 6 * len(g) - 12 - g.size() <= 3
    bridge = (0, 17) if (0, 17) in E else (2, 17)
    target = (2 - bridge[0], 17)
    assert bridge in E and any(set(t) <= A - {bridge[0]} for t in S[target])
    return bridge


def connectivity(g, S, skip=None):

    t, cs = formula(g, S, 0)
    var = {e: i for i, e in enumerate(sorted(g.edges), 1)}

    w, z = 3, 4
    assert (w, z) in var

    # force connectivity after deleting suitable vertices
    def connected(sign, removed, guards):
        nonlocal t
        alive = set(g) - set(removed)
        D = {e: sign * y for e, y in var.items() if set(e) <= alive}
        while len(alive) > 1:
            x = min(
                sorted(alive),
                key=lambda x: sum(pair(x, j) in D for j in alive if j != x),
            )
            alive.remove(x)
            ns = sorted(j for j in alive if pair(j, x) in D)
            cs.append(guards + [D[pair(x, j)] for j in ns])
            for a, b in combinations(ns, 2):
                e = a, b
                p, q = D[pair(a, x)], D[pair(b, x)]
                old = [D[e]] if e in D else []
                t += 1
                cs.extend([[-t, *old, p], [-t, *old, q]])
                D[e] = t

    cs[0] = [var[w, z]]
    connected(-1, [w, z], [])
    connected(1, [w, z] + ([] if skip is None else [skip]), [])
    if skip is not None:
        for v in sorted(g[skip]):
            cs.append([(1 if v in [w, z] else -1) * var[pair(skip, v)]])
    return t, cs


def special(g, seals, chosen=None):
    # The deficit-one cut uses only the common edge 34.
    # The four-contact separator uses the triangle on chosen,3,4.
    n = len(g)
    edges = sorted(g.edges)
    var = {e: j for j, e in enumerate(edges, 1)}
    top, clauses = formula(g, seals, 0)
    if chosen is None:
        shared = {(3, 4)}
        extra = [3, 4]
        clauses[0] = [var[3, 4]]
        exempt = {3, 4}
    else:
        shared = complete((chosen, 3, 4))
        extra = [0, 2, 3, 4, 17]
        exempt = {0, 2, 3, 4}
        bridge = support_graph(g, seals)
        clauses[0] = [var[bridge]]
        for a in [0, 2]:
            clauses.append([var[a, 3], var[a, 4]])
        for j in sorted(set(g[2 - chosen]) - {0, 2, 3, 4, *range(11, 17)}):
            clauses.append([var[pair(2 - chosen, j)]])
    # Sort the bit vectors to fixed neighbours within each free twin class.
    classes = twin_classes(g)
    fixed = sorted([c[0] for c in classes if len(c) == 1] + list(edges[0]) + extra)
    for c in classes:
        group = sorted(set(c) - set(fixed))
        for a, b in pairwise(group):
            eq = None
            for x in sorted(set(fixed) & set(g[a])):
                i, j = var[pair(a, x)], var[pair(b, x)]
                guard = [-eq] if eq else []
                clauses.append(guard + [-i, j])
                top += 1
                eq = top
                clauses.extend([guard + [i, j, eq], guard + [-i, -j, eq]])

    incident_faces = {e: [] for e in edges}
    for tri in combinations(range(n), 3):
        te = list(combinations(tri, 2))
        if not all(e in var for e in te):
            continue
        top += 1
        for e in te:
            incident_faces[e].append(top)
        xs = [var[e] for e in te if e not in shared]
        for y in xs[1:]:
            clauses.extend([[-top, -xs[0], y], [-top, xs[0], -y]])

    for e, faces in incident_faces.items():
        if e in shared:
            continue
        if len(faces) < 2:
            clauses.append([])
        clauses.extend([f for f in faces if f != omitted] for omitted in faces)
        clauses.extend([-a, -b, -c] for a, b, c in combinations(faces, 3))
    for v in sorted(set(g) - exempt):
        incident = [var[pair(v, w)] for w in sorted(g[v])]
        for omitted in combinations(incident, 2):
            others = [x for x in incident if x not in omitted]
            clauses.extend([others, [-x for x in others]])
    return top, clauses


def jobs(path):
    data = list(rows(path))
    assert len(data) == 4320
    counts = Counter()
    for i in representatives([g for g, e, m in data]):
        g, e, m = data[i]
        S = get_seals(g, 0)
        for z, T in m:
            S[z].add(T)
        d = 6 * len(g) - 12 - g.size()
        if i in SHORT:
            shortcut(g, e, SHORT[i])
            counts["shorter"] += 1
        elif i in FOUR_CONTACTS:
            for c in (0, 2):
                yield f"contact-{i}-{c}", special(g, S, c)
            counts["two active tips"] += 1
        elif i == 2250:
            assert d == 1 and g.has_edge(3, 4)
            yield "connected-2250", connectivity(g, S)
            yield "cut-2250", special(g, S)
            for c in twin_classes(g):
                sites = sorted(set(c) - {3, 4})
                if sites:
                    yield f"singleton-{sites[0]}", connectivity(g, S, sites[0])
            counts["one missing edge and a separating pair"] += 1
        elif i in CONNECTED:
            assert d == 0
            yield f"connected-{i}", connectivity(g, S)
            counts["connectivity"] += 1
        elif d <= 1 and seam_of(g, S):
            counts["old separator"] += 1
        elif i in TRIANGLES:
            assert d in (0, 1)
            yield f"triangles-{i}", formula(g, S, 1)
            counts[f"triangle d={d}"] += 1
        else:
            yield f"paths-{i}", formula(g, S, 0)
            counts["paths"] += 1
    assert sum(counts.values()) == 277
    print(counts)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("checker", type=Path)
    parser.add_argument("census", type=Path)
    parser.add_argument("--generate", action="store_true")
    args = parser.parse_args()
    cone_check()
    verify(args, HERE / "four.drat.json.gz", jobs(args.census))
