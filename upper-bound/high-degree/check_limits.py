"""Two examples showing where the three-set method stops. See section 3 of FOUR_HIGH_VERTICES.md.

    python3 check_limits.py

Standard library only (networkx is used for planarity if it is installed). A few seconds.

In both, four vertices a, b, c, d of high degree are mutually adjacent, and no three independent
sets S1, S2, S3 have a union containing at least deg(v) - 9 neighbours of every high vertex v
outside it. It is enough to test maximal independent sets, as larger sets only help.

1. A graph on 32 vertices with two explicit planar layers. The high vertices have degree 31.
2. A graph on 22 vertices with high vertices of degree 16. It has no K9 and 6 * 22 - 12 edges.
   It is not biplanar: 21 of its vertices span more than 6 * 21 - 12 edges.
"""

import itertools


def neighbourhoods(n, edges):
    near = [0] * n
    for u, v in edges:
        near[u] |= 1 << v
        near[v] |= 1 << u
    return near


def maximal_independent_sets(n, near):
    """Bron-Kerbosch with pivoting, on the complement."""
    full, found = (1 << n) - 1, []
    free = [full & ~near[v] & ~(1 << v) for v in range(n)]

    def grow(chosen, open_, closed):
        if not open_:
            if not closed:
                found.append(chosen)
            return
        pivot = max((v for v in range(n) if (open_ | closed) >> v & 1), key=lambda v: (free[v] & open_).bit_count())
        for v in range(n):
            if open_ >> v & 1 and not free[pivot] >> v & 1:
                grow(chosen | 1 << v, open_ & free[v], closed & free[v])
                open_ &= ~(1 << v)
                closed |= 1 << v

    grow(0, full, 0)
    return found


def suitable(near, high, s):
    return all(s >> v & 1 or (near[v] & s).bit_count() >= near[v].bit_count() - 9 for v in high)


def no_suitable_set(near, high, sets):
    """No union of three of the given sets is suitable. Only the parts seen by the high vertices matter."""
    return not any(suitable(near, high, x | y | z) for x, y, z in itertools.combinations_with_replacement(sets, 3))


def clique_number(n, near):
    best = 0

    def grow(size, open_):
        nonlocal best
        best = max(best, size)
        while open_ and size + open_.bit_count() > best:
            v = open_.bit_length() - 1
            open_ ^= 1 << v
            grow(size + 1, open_ & near[v])

    grow(0, (1 << n) - 1)
    return best


def large_example():
    a, b, c, d = 28, 29, 30, 31
    path = [(i, i + 1) for i in range(27)]
    order = [4 * k + i for k in range(7) for i in (1, 3, 0, 2)]
    cycle = [(order[i], order[(i + 1) % 28]) for i in range(28)]
    layer1 = path + [(x, v) for x in (a, b) for v in range(28)] + list(itertools.combinations((a, b, c, d), 2))
    layer2 = cycle + [(x, v) for x in (c, d) for v in range(28)]
    try:
        import networkx as nx
        assert nx.check_planarity(nx.Graph(layer1))[0] and nx.check_planarity(nx.Graph(layer2))[0]
        planar = "both layers planar"
    except ImportError:
        planar = "networkx not installed, planarity left to the description in the note"
    near = neighbourhoods(32, layer1 + layer2)
    high = (a, b, c, d)
    assert all(near[v].bit_count() == 31 for v in high)
    blocks = [range(4 * k, 4 * k + 4) for k in range(7)]
    assert all(near[u] >> v & 1 for block in blocks for u, v in itertools.combinations(block, 2))
    # So an independent set has at most seven vertices, or is a single high vertex, and three of them
    # contain at most 21 neighbours of a high vertex outside them. It would need 22.
    sizes = [s.bit_count() for s in maximal_independent_sets(32, near)]
    assert max(sizes) == 7 and 3 * 7 < 31 - 9
    print(f"1. 32 vertices, high degrees 31, {planar}: independent sets have at most 7 vertices, 21 < 22")


ROWS = """0123: | 0123:0 | 0123:0,1 | 0123:0,1,2 | 0123:0,2,3 | 0123:1 | 012:0,1,2,3,4 | 013:1,5 | 013:0,1,5,7
023:0,2,3,4,6 | 023:1,5,7,8,9 | 03:1,5,7,8,9,10 | 03:4,5,7,8,9,10,11 | 12:1,5,6 | 12:1,5,6,13 | 12:1,5,6,13,14
12:1,5,6,13,14,15 | 3:"""


def small_example():
    """Row i lists the high vertices adjacent to outside vertex i, then its earlier outside neighbours."""
    rows = [r.strip() for r in ROWS.replace("\n", " | ").split("|")]
    high = (18, 19, 20, 21)
    edges = list(itertools.combinations(high, 2))
    for i, row in enumerate(rows):
        types, _, earlier = row.partition(":")
        edges += [(i, 18 + int(t)) for t in types]
        edges += [(int(j), i) for j in earlier.split(",") if j]
    n = 22
    near = neighbourhoods(n, edges)
    assert len(set(edges)) == len(edges) == 6 * n - 12
    assert all(near[v].bit_count() == 16 for v in high)
    clique = clique_number(n, near)
    assert clique <= 8
    inner = [e for e in edges if 17 not in e]
    assert len(inner) > 6 * (n - 1) - 12
    sets = maximal_independent_sets(n, near)
    assert no_suitable_set(near, high, sets)
    print(f"2. 22 vertices, {len(edges)} edges, high degrees 16, clique number {clique}: none of the unions of "
          f"three of the {len(sets)} maximal independent sets is suitable (but 21 vertices span {len(inner)} edges, "
          f"so it is not biplanar)")


if __name__ == "__main__":
    large_example()
    small_example()
