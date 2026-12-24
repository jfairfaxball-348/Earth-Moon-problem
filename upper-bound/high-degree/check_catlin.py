"""Checks on Catlin's graph C5[K3] (a five-cycle with each vertex replaced by a triangle),
used in the addition to Theorem 4 of FOUR_HIGH_VERTICES.md.

    python3 check_catlin.py

Standard library only, a few seconds. It checks that

1. the graph has 15 vertices, degree 8, clique number 6, independence number 2 and
   chromatic number 8, that deleting any vertex leaves a 7-colourable graph, and that
   the two layers printed below are planar triangulation subgraphs covering all 60 edges
   (planarity is checked with networkx if it is installed);
2. the graph can be coloured from any lists of seven colours that are not all equal.
   If the lists differ, some edge xy has a colour c in L(x) but not in L(y). Give x the
   colour c. Then y and the non-neighbours of x keep 7 colours, the other neighbours of
   x at least 6. By Alon and Tarsi, the rest can be coloured if the polynomial
   prod (z_u - z_v) over its edges has a monomial with nonzero coefficient and exponents
   below the list sizes. We evaluate the sum of all such monomials at random points
   modulo two primes. A nonzero value proves that one of the coefficients is not zero;
3. the only vertex sets Y for which every vertex of Y has at least four neighbours in Y
   and every other vertex has at most two are the empty set and the whole graph.
"""

import itertools
import random

V = range(15)


def joined(u, v):
    return u != v and (u // 3 - v // 3) % 5 in (0, 1, 4)


EDGES = [(u, v) for u, v in itertools.combinations(V, 2) if joined(u, v)]
NEAR = [sum(1 << v for v in V if joined(u, v)) for u in V]
LAYER1 = [(0, 2), (0, 4), (2, 4), (3, 4), (0, 5), (4, 5), (3, 6), (4, 6), (5, 6), (3, 7), (4, 7),
          (5, 7), (6, 7), (4, 8), (5, 8), (6, 8), (6, 9), (7, 9), (8, 11), (0, 12), (1, 12),
          (10, 12), (11, 12), (0, 13), (1, 13), (2, 13), (11, 13), (12, 13), (1, 14), (10, 14),
          (11, 14), (12, 14), (13, 14)]


def colourable(vertices, k):
    """Exact test by backtracking, with colours introduced in order."""
    vertices = sorted(vertices, key=lambda v: -bin(NEAR[v]).count("1"))
    classes = []

    def go(i):
        if i == len(vertices):
            return True
        v = vertices[i]
        for j in range(len(classes)):
            if not classes[j] & NEAR[v]:
                classes[j] |= 1 << v
                if go(i + 1):
                    return True
                classes[j] ^= 1 << v
        if len(classes) < k:
            classes.append(1 << v)
            if go(i + 1):
                return True
            classes.pop()
        return False

    return go(0)


def capped_value(vertices, edges, cap, seed, p):
    """Sum of the monomials of prod (z_u - z_v) with exponents at most cap, at a random point mod p."""
    rng = random.Random(seed)
    point = {v: rng.randrange(1, p) for v in vertices}
    order = sorted(vertices)
    if seed % 2:
        order.reverse()
    edges = {frozenset(e) for e in edges}
    active, state = [], {(): 1}
    for i, v in enumerate(order):
        later = [u for u in order[i + 1:] if frozenset((u, v)) in edges]
        for u in [v] + later:
            if u not in active:
                active.append(u)
                state = {s + (0,): c for s, c in state.items()}
        a = active.index(v)
        for u in later:
            b, new = active.index(u), {}
            for s, c in state.items():
                for at, w, sign in ((a, v, 1), (b, u, -1)):
                    if s[at] < cap[w]:
                        t = s[:at] + (s[at] + 1,) + s[at + 1:]
                        new[t] = (new.get(t, 0) + sign * c) % p
            state = new
        new = {}
        for s, c in state.items():
            t = s[:a] + s[a + 1:]
            new[t] = (new.get(t, 0) + c * pow(point[v], s[a], p)) % p
        active.pop(a)
        state = new
    return state.get((), 0)


PRIMES = ((1 << 61) - 1, (1 << 31) - 1)


def nonzero(vertices, edges, cap):
    return [capped_value(vertices, edges, cap, seed, p) != 0 for seed, p in enumerate(PRIMES)]


def main():
    assert len(EDGES) == 60 and all(bin(NEAR[v]).count("1") == 8 for v in V)
    assert not any(all(joined(u, v) for u, v in itertools.combinations(c, 2)) for c in itertools.combinations(V, 7))
    assert all(any(joined(u, v) for u, v in itertools.combinations(c, 2)) for c in itertools.combinations(V, 3))
    assert colourable(V, 8) and not colourable(V, 7)
    assert all(colourable([v for v in V if v != x], 7) for x in V)
    print("1. C5[K3]: 8-regular, clique number 6, independence number 2, chromatic number 8, critical")
    assert set(LAYER1) <= set(EDGES)
    layer2 = sorted(set(EDGES) - set(LAYER1))
    try:
        import networkx as nx
        assert nx.check_planarity(nx.Graph(LAYER1))[0] and nx.check_planarity(nx.Graph(layer2))[0]
        print("   and biplanar: both layers of the stored split are planar")
    except ImportError:
        print("   (networkx not installed: planarity of the two stored layers not checked)")

    # controls for the polynomial routine: known answers on small graphs
    cycle = lambda n: [(i, (i + 1) % n) for i in range(n)]
    assert all(nonzero(range(4), cycle(4), dict.fromkeys(range(4), 1)))        # C4 is 2-choosable
    assert not any(nonzero(range(5), cycle(5), dict.fromkeys(range(5), 1)))    # C5 is not
    k4 = list(itertools.combinations(range(4), 2))
    assert all(nonzero(range(4), k4, dict(enumerate((0, 1, 2, 3)))))
    assert not any(nonzero(range(4), k4, dict.fromkeys(range(4), 2)))          # K4 is not 3-colourable
    assert not any(nonzero(V, EDGES, dict.fromkeys(V, 6)))                     # nor C5[K3] 7-colourable
    for y, kind in ((1, "inside a triangle"), (3, "between two triangles")):
        x = 0
        rest = [v for v in V if v != x]
        cap = {v: 6 if v == y or not joined(v, x) else 5 for v in rest}
        assert all(nonzero(rest, [e for e in EDGES if x not in e], cap))
        print(f"2. lists differing on an edge {kind}: colourable (nonzero modulo both primes)")

    kept = [Y for Y in range(1 << 15)
            if all(bin(NEAR[v] & Y).count("1") >= 4 if Y >> v & 1 else bin(NEAR[v] & Y).count("1") <= 2 for v in V)]
    assert kept == [0, (1 << 15) - 1]
    print("3. no proper nonempty vertex set satisfies the two degree conditions")


if __name__ == "__main__":
    main()
