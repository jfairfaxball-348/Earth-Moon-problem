"""Four-contact equality cases using CONTACTS.md and DEFICIT.md."""

from itertools import combinations, pairwise

from check import complete, deficit, pair, formula
from constraints import connected, twin_classes
from certify import relabel


def normalize(g, S, hint):
    c, x, w, z, p, a = hint
    D = set(range(p, p + 6))
    V = sorted(set(g) - D - {c, x, w, z, a})
    assert len(g) >= 18
    h, A = relabel(g, S, [c, V[0], x, w, z, *V[1:7], *sorted(D), a])
    U = set(range(11, 17))
    B = U | {0, 2, 3, 4}
    assert complete(B) - set(h.edges) == {(0, 2), (11, 12)}
    assert all(set(h[v]) <= B for v in U)
    assert deficit(h) <= 3 and deficit(h.subgraph(set(h) - U)) <= 5
    assert h.has_edge(0, 17) and any(set(t).isdisjoint(U | {0}) for t in A[2, 17])
    return h, A


def contact(g, seals, chosen, fan=False):
    assert (chosen in (0, 2) or fan and chosen is None) and deficit(g) == 3
    n = len(g)
    edges = sorted(g.edges)
    var = {e: j for j, e in enumerate(edges, 1)}
    top, clauses = formula(g, seals, 0)
    shared = complete((chosen, 3, 4)) if chosen is not None else complete((0, 2, 3, 4))
    extra = [0, 2, 3, 4, 17]
    exempt = {0, 2, 3, 4}
    if not fan:
        clauses[0] = [var[0, 17]]
    elif chosen is None:
        clauses[0] = [var[3, 4]]
    else:
        clauses.pop(0)
        for a in (0, 2):
            clauses.append(
                [
                    var[pair(a, j)]
                    for j in sorted(set(g[a]) - {0, 2, 3, 4, *range(11, 17)})
                ]
            )
    if chosen is not None:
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

    # Positive separation, negative exterior connectivity and no cut vertex.
    X = {v: top + j for j, v in enumerate(sorted(set(g) - {3, 4}), 1)}
    clauses += [[X[0]], [-X[2]]]
    for (a, b), j in var.items():
        if a in X and b in X:
            clauses.extend([[-j, X[a], -X[b]], [-j, -X[a], X[b]]])
    O = set(g) - {0, 2, 3, 4, *range(11, 17)}
    if chosen is None:
        top += len(X)
        Y = {v: top + j for j, v in enumerate(sorted(X), 1)}
        clauses += [[Y[0]], [-Y[2]]]
        for (a, b), j in var.items():
            if a in Y and b in Y:
                clauses.extend([[j, Y[a], -Y[b]], [j, -Y[a], Y[b]]])
        base = top + len(Y), clauses
    else:
        base = connected(g, (top + len(X), clauses), -1, O | {chosen})
    for sign in (1, -1):
        for v in (0, 2, 3, 4):
            base = connected(g, base, sign, set(g) - {v})
    return base


def fan_graph(g):
    # Exact input to the separate four-bridge calculation.
    assert len(g) == 23 and deficit(g) == 3
    B = complete({0, 2, 3, 4, *range(11, 17)}) - {(0, 2), (11, 12)}
    L = complete(set(range(11)) - {2}) - {(0, 1), (0, 5), (6, 7)}
    R = complete({0, 3, 4, 6, *range(17, 23)}) - {(0, 17), (0, 18), (6, 19)}
    assert set(g.edges) == B | L | R | {(1, 2), (2, 5), (2, 17), (2, 18), (7, 19)}
    assert deficit(g.subgraph(set(g) - set(range(11, 17)))) == 5
