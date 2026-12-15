"""Optional extra necessary conditions, using the common edge variable order."""

from itertools import combinations
import sys

from check import HERE, complete, deficit, formula, pair
from leaf import twin_classes

sys.path.insert(0, str(HERE.parent / "2026-12-14-hajos-overlap"))
from certify import connected


def exits(g, S, base, limit=9):
    # In a support sealing xy, the tips are connected in either layer.
    # At any common neighbour using both spokes on a layer there have
    # to be at least two other edges in the restriction at that vertex.
    top, cs = base
    var = {e: i for i, e in enumerate(sorted(g.edges), 1)}
    for (x, y), sets in sorted(S.items()):
        for body in sorted(sets):
            if len(body) + 2 > limit:
                continue
            W = set(body) | {x, y}
            for u in (x, y):
                ns = [var[pair(u, v)] for v in sorted(set(g[u]) & W)]
                cs.extend((ns, [-a for a in ns]))
            for v in sorted(set(body) & set(g[x]) & set(g[y])):
                others = [var[pair(v, j)] for j in sorted(set(g[v]) & set(body))]
                for sign in (1, -1):
                    prefix = [-sign * var[pair(v, t)] for t in (x, y)]
                    if not others:
                        cs.append(prefix)
                    for a in others:
                        cs.append(prefix + [sign * j for j in others if j != a])
    return top, cs


def pairs(g, base, n):
    # At deficit one, a separating pair must be an edge on that layer.
    assert deficit(g) in (0, 1)
    var = {e: i for i, e in enumerate(sorted(g.edges), 1)}
    top, cs = base
    hubs = sorted(g, key=lambda i: (-g.degree(i), i))[:n]
    for v, w in combinations(hubs, 2):
        for sign in (1, -1):
            m = len(cs)
            top, cs = connected(g, (top, cs), sign, set(g) - {v, w})
            if deficit(g) == 1 and pair(v, w) in var:
                for c in cs[m:]:
                    c.append(sign * var[pair(v, w)])
    return top, cs


def links(g, base, count, signs=(-1, 1)):
    """Require connected links at the chosen sites, one layer at a time."""
    top, cs = base
    var = {e: i for i, e in enumerate(sorted(g.edges), 1)}
    hubs = sorted(g, key=lambda x: -g.degree(x))[:count]
    for v in hubs:
        for sign in signs:
            alive = set(g[v])
            active = {i: sign * var[pair(i, v)] for i in alive}
            D = {}
            for e, y in var.items():
                if set(e) <= alive:
                    top += 1
                    cs.extend(
                        [[-top, sign * y], [-top, active[e[0]]], [-top, active[e[1]]]]
                    )
                    D[e] = top
            while len(alive) > 1:
                x = min(
                    sorted(alive),
                    key=lambda j: sum(pair(i, j) in D for i in alive if j != i),
                )
                alive.remove(x)
                ns = sorted(j for j in alive if pair(j, x) in D)
                for j in sorted(alive):
                    cs.append([-active[x], -active[j]] + [D[pair(i, x)] for i in ns])
                for i, j in combinations(ns, 2):
                    old = [D[i, j]] if (i, j) in D else []
                    top += 1
                    cs.extend(
                        [[-top, *old, D[pair(i, x)]], [-top, *old, D[pair(j, x)]]]
                    )
                    D[i, j] = top
    return top, cs


def quad(g, S):
    from barrier import low, stars

    assert low(g, S) == "quads"
    top, cs = formula(g, S, 0)
    var = {e: j for j, e in enumerate(sorted(g.edges), 1)}
    fixed = set(min(var)) | {c[0] for c in twin_classes(g) if len(c) == 1}
    for c in twin_classes(g):
        free = sorted(set(c) - fixed)
        for x, y in zip(free, free[1:]):
            guard = []
            for w in sorted(fixed & set(g[x])):
                i, j = var[pair(x, w)], var[pair(y, w)]
                cs.append(guard + [-i, j])
                top += 1
                cs.extend((guard + [i, j, top], guard + [-i, -j, top]))
                guard = [-top]
    gaps = set(S)
    for B in stars(g, S):
        gaps |= complete(B) - set(g.edges)
    E = [e for e in var if len(set(g[e[0]]) & set(g[e[1]])) < 2]
    assert len(E) == 2
    faces = {e: [] for e in var}

    def face(f):
        nonlocal top
        top += 1
        for e in f:
            faces[e].append(top)
        v = [var[e] for e in f]
        cs.extend([-top, -a, b] for a, b in zip(v, v[1:] + v[:1]))
        return top

    for a, b, c in combinations(g, 3):
        if complete([a, b, c]) <= set(var):
            face([(a, b), (b, c), (a, c)])
    for x, y in E:
        fs = []
        for j in sorted(set(g[x]) - {y}):
            for k in sorted(set(g[y]) & set(g[j]) - {x}):
                if complete((x, y, j, k)) & gaps:
                    continue
                fs.append(face([pair(x, y), pair(y, k), pair(k, j), pair(j, x)]))
        cs.append(fs)
        cs.extend([-a, -b] for a, b in combinations(fs, 2))
    for e, fs in faces.items():
        cs.extend([a for a in fs if a != b] for b in fs)
        cs.extend([-a, -b, -c] for a, b, c in combinations(fs, 3))
    return exits(g, S, (top, cs))
