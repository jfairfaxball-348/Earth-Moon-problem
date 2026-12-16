"""Exterior completion and a counterexample to a stronger geometric conjecture."""

from itertools import combinations

from check import complete, nx, pair
from frames import RED


def stars(g, seals):
    # Look for two ten-site frames with a common gap. Each K9-e has
    # a seven-vertex body. Recognise a frame from two such bodies.
    E = set(g.edges)
    seen = set()
    for gap, bodies in seals.items():
        frames = set()
        for s, t in combinations(bodies, 2):
            B = frozenset(gap + s + t)
            if len(B) != 10:
                continue
            missing = complete(B) - E
            if (
                len(missing) == 2
                and gap in missing
                and len(set.union(*map(set, missing))) == 4
            ):
                frames.add(B)
        for U, W in combinations(sorted(frames, key=sorted), 2):
            B = U | W
            if B not in seen:
                seen.add(B)
                yield B


def barrier(g, S):
    for B in stars(g, S):
        C = {x for x in B if set(g[x]) - B}
        if len(C) != 4:
            continue
        # Every absent pair in the induced star is sealed. On C we want
        # a path of three missing pairs. Identify the two end edges.
        P = nx.Graph()
        P.add_nodes_from(C)
        P.add_edges_from(complete(C) - set(g.edges))
        if sorted(dict(P.degree).values()) != [1, 1, 2, 2]:
            continue
        ends = sorted(x for x in C if P.degree(x) == 1)
        roots = [set(P[x]) | {x} for x in ends]
        assert roots[0].isdisjoint(roots[1])
        # Find a seven-clique seeing both contracted sites.
        T = [v for v in g if v not in B and all(set(g[v]) & R for R in roots)]
        if any(len(c) >= 7 for c in nx.find_cliques(g.subgraph(T))):
            return True
    return False


def counterexample():
    X = set(range(12))
    e, r, a, b = (0, 1), 11, 8, 9
    L, R = X - {10}, X - {8}
    holes = {e, (2, 8), (3, 10), (8, 10), (8, 11), (9, 10), (9, 11)}
    E = complete(X) - holes
    assert set(RED) <= E
    for edges in [set(RED), E - set(RED)]:
        h = nx.empty_graph(12)
        h.add_edges_from(sorted(edges))
        planar, rotation = nx.check_planarity(h)
        assert planar
        rotation.check_structure()
        assert {pair(*edge) for edge in rotation.edges} == edges
    assert (complete(L) | complete(R)) - holes == E
    assert pair(a, b) in E and {r, a, *e} <= L and {r, b, *e} <= R
    for T, m in [(L, pair(r, a)), (R, pair(r, b))]:
        assert {e, m} <= complete(T) - E
        for gap in (e, m):
            restored = E | {gap}
            if any(complete(S) <= restored for S in combinations(T, 9)):
                continue
            missing = complete(T) - restored
            # K11 minus three independent edges.
            assert len(missing) == 3 and len(set.union(*map(set, missing))) == 6
    phi = {8: 2, 10: 3, 11: 9}
    assert len({phi.get(x, x) for x in X}) == 9
    assert all(phi.get(x, x) != phi.get(y, y) for x, y in E | {e})
    print("Counterexample verified on 12 sites with 29 + 30 edges")


if __name__ == "__main__":
    counterexample()


def outer(g, S):
    for (x, y), bodies in S.items():
        for body in bodies:
            W = set(g[x]) & set(g[y]) - set(body)
            if len(W) >= 2 and g.subgraph(W).size() > 4 * len(W) - 6:
                return True
    return False


def low(g, S):
    """Return 'charge' for a deficit contradiction, 'quads' for tightness."""
    assert len(g) >= 10
    d = 6 * len(g) - 12 - g.size()
    E = set(g.edges)
    gaps = set(S)
    for B in stars(g, S):
        gaps |= complete(B) - E
    if d == 2:
        for e, f in combinations(sorted(E), 2):
            common = [len(set(g[x]) & set(g[y])) for x, y in (e, f)]
            if any(z > 1 for z in common) or not gaps & complete(set(e + f)):
                continue
            if min(common) == 0:
                return "charge"
            if len(set(e + f)) == 4:
                return "quads"
    if d == 3:
        # Three low edges including a zero. Seek a matching of total
        # demand >= 4 in which no pair lies on a common 4-cycle.
        demands = {e: 2 - len(set(g[e[0]]) & set(g[e[1]])) for e in E}
        for r in [2, 3]:
            for M in combinations([e for e, v in demands.items() if v > 0], r):
                if (
                    len(set().union(*map(set, M))) != 2 * r
                    or sum(demands[e] for e in M) < 4
                ):
                    continue
                if all(
                    not any({pair(a, x), pair(b, y)} <= E for x, y in (f, f[::-1]))
                    for (a, b), f in combinations(M, 2)
                ):
                    return "charge"
    return None
