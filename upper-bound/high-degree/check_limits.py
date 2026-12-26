"""Examples showing where the methods stop (sections 3 and 4 of FOUR_HIGH_VERTICES.md), and the order
of the unknown graph F (after Theorem 4).

    python3 check_limits.py

Standard library only (networkx is used for planarity if it is installed). A few seconds.

In examples 1 and 2, four vertices a, b, c, d of high degree are mutually adjacent, and no three
independent sets S1, S2, S3 have a union containing at least deg(v) - 9 neighbours of every high
vertex v outside it. It is enough to test maximal independent sets, as larger sets only help.

1. Two graphs with explicit planar layers: 30 vertices with high degrees 18, 18, 19, 19, and
   23 vertices with high degrees 16, 16, 17, 22.
2. A graph on 22 vertices with high vertices of degree 16. It has no K9 and 6 * 22 - 12 edges.
   It is not biplanar: 21 of its vertices span more than 6 * 21 - 12 edges.
3. Four sets. A chain of four K4s, consecutive ones completely joined, has two planar layers. Let the
   first and the last K4 be the high vertices. In every 4-colouring of them, every vertex of the K8
   in the middle has neighbours of all four colours, so four sets containing the high vertices miss it.
4. K2 v C5[3,2,3,3,2], a five-cycle with its vertices replaced by cliques of these sizes and two more
   vertices joined to everything, is biplanar and needs nine colours. The two extra vertices have
   degree 14, and all others have degree at most 9.
5. A biplanar graph on 23 vertices that needs nine colours, although its vertices of degree at least 10 are
   not adjacent.  It comes from example 4: a K8 takes over two edges of one of the two extra vertices.
6. K5 joined to 12 independent vertices is biplanar. So five mutually adjacent vertices of high degree can have
   12 common neighbours. This is the largest number: K5,13 has 65 edges, and two planar bipartite layers on
   18 vertices have at most 64.
7. None of the 8-critical graphs with a K7 on 15 vertices (at most 60 edges) or 16 vertices (at most
   64 edges) listed in validation/lower-bound/m1-below-19 has maximum degree at most 8.
"""

import itertools
import os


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


# Disjoint cliques, each joined to some of the high vertices 0, 1, 2, 3: (high vertices, size), and two layers.
CLIQUES = [
    ([((0, 2), 6), ((1, 3), 6), ((2, 3), 4), ((0, 1, 2), 5), ((0, 1, 3), 5)], """
0-1 0-2 2-3 4-9 5-6 5-8 6-7 6-8 0-4 0-5 0-6 0-7 0-8 0-9 2-7 2-8 10-11 10-12 10-15 11-14 11-15 12-14 13-14
14-15 1-10 1-11 1-12 1-13 1-14 17-18 18-19 2-16 2-17 2-18 2-19 3-16 3-17 20-21 20-23 21-22 21-24 0-20 0-21
0-22 0-24 1-21 1-23 1-24 2-22 25-29 27-28 27-29 28-29 0-25 0-28 0-29 1-26 3-25 3-27 3-28 3-29
|
0-3 1-2 1-3 4-5 4-6 4-7 4-8 5-7 5-9 6-9 7-8 7-9 8-9 2-4 2-5 2-6 2-9 10-13 10-14 11-12 11-13 12-13 12-15
13-15 1-15 3-10 3-11 3-12 3-13 3-14 3-15 16-17 16-18 16-19 17-19 3-18 3-19 20-22 20-24 21-23 22-23 22-24
23-24 0-23 1-20 1-22 2-20 2-21 2-23 2-24 25-26 25-27 25-28 26-27 26-28 26-29 0-26 0-27 1-25 1-27 1-28 1-29
3-26"""),
    ([((0, 1), 6), ((1, 2, 3), 5), ((0, 1, 2, 3), 4), ((0, 1, 2, 3), 4)], """
0-1 0-2 1-2 1-3 2-3 4-5 4-6 4-7 4-8 4-9 5-6 5-7 5-8 6-7 7-8 7-9 8-9 0-4 0-5 0-6 1-4 10-13 11-13 11-14 12-13
13-14 1-10 2-10 2-13 2-14 3-10 3-11 3-12 3-13 3-14 15-16 16-18 17-18 1-15 2-15 2-16 2-17 2-18 3-15 3-16 3-17
3-18 19-20 19-21 19-22 20-21 20-22 21-22 0-19 0-20 0-21 1-19 1-21 2-19
|
0-3 5-9 6-8 6-9 0-7 0-8 0-9 1-5 1-6 1-7 1-8 1-9 10-11 10-12 10-14 11-12 12-14 1-11 1-12 1-13 1-14 2-11 2-12
15-17 15-18 16-17 0-15 0-16 0-17 0-18 1-16 1-17 1-18 0-22 1-20 1-22 2-20 2-21 2-22 3-19 3-20 3-21 3-22""")]


def read_layers(text):
    return [[tuple(map(int, e.split("-"))) for e in part.split()] for part in text.split("|")]


def planar(layers):
    try:
        import networkx as nx
    except ImportError:
        return "networkx not installed, planarity not checked"
    assert all(nx.check_planarity(nx.Graph(layer))[0] for layer in layers)
    return "both layers planar"


def clique_examples():
    high = range(4)
    for cliques, text in CLIQUES:
        n, edges = 4, list(itertools.combinations(high, 2))
        for joined, size in cliques:
            block = range(n, n + size)
            edges += list(itertools.combinations(block, 2)) + [(v, x) for v in joined for x in block]
            n += size
        layers = read_layers(text)
        assert sorted(layers[0] + layers[1]) == sorted(edges)
        degree = [sum(v in e for e in edges) for v in high]
        # Let U be the high vertices in S, each in its own class. A class contains at most one vertex of a
        # clique, and none if its high vertex is joined to the clique. So S contains at most 3 - |U & joined|
        # vertices of it, and these bounds can be reached for all cliques at once.
        for k in range(4):
            for u in itertools.combinations(high, k):
                left = [3 - k + sum(max(0, size - 3 + len(set(u) & set(joined)))
                                    for joined, size in cliques if v in joined) for v in high if v not in u]
                assert max(left) >= 10
        print(f"1. {n} vertices, {len(edges)} edges, high degrees {degree}, {planar(layers)}: whatever S is, "
              f"some high vertex outside S keeps at least 10 neighbours")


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


CHAIN = """0-1 0-2 0-3 0-4 0-5 0-6 0-7 1-2 1-3 1-4 1-5 1-6 1-7 2-3 2-4 3-6 5-6 5-7 5-8 5-9 5-10 5-11 7-8 7-9
7-11 8-10 8-15 9-10 9-11 9-12 9-13 9-14 9-15 10-12 10-13 10-14 10-15 13-14 13-15
| 2-5 2-6 2-7 3-4 3-5 3-7 4-5 4-6 4-7 4-8 4-9 4-10 4-11 6-7 6-8 6-9 6-10 6-11 7-10 8-9 8-11 8-12 8-13
8-14 10-11 11-12 11-13 11-14 11-15 12-13 12-14 12-15 14-15"""


def chain_example():
    layers = read_layers(CHAIN)
    edges = [(u, v) for u, v in itertools.combinations(range(16), 2) if v // 4 - u // 4 <= 1]
    assert sorted(layers[0] + layers[1]) == edges
    near = neighbourhoods(16, edges)
    for perm in itertools.permutations(range(4)):
        classes = [1 << i | 1 << 12 + perm[i] for i in range(4)]
        assert all(near[v] & c for v in range(4, 12) for c in classes)
    print(f"3. chain of four K4s, {len(edges)} edges, {planar(layers)}: the middle K8 sees every colour in all 24 colourings")


TWO_LARGE = """0-1 0-4 0-5 0-6 0-7 0-8 0-9 0-10 0-11 0-12 0-13 0-14 1-3 1-5 1-6 1-7 1-8 2-3 2-4 2-5 2-6 3-5 3-6 4-5 4-6
5-9 6-7 7-8 7-10 7-12 8-12 10-12 10-13 11-13 11-14 12-13 12-14 13-14
| 0-2 0-3 1-2 1-4 1-9 1-10 1-11 1-12 1-13 1-14 2-13 2-14 3-4 3-13 3-14 4-13 4-14 5-6 5-7 5-8 6-8 6-9 7-9
7-11 8-9 8-10 8-11 9-10 9-11 9-12 10-11 10-14 11-12"""


def two_large_vertices():
    layers = read_layers(TWO_LARGE)
    bag = [x for x, size in enumerate((3, 2, 3, 3, 2)) for _ in range(size)]
    edges = [(u, v) for u, v in itertools.combinations(range(15), 2)
             if u < 2 or (bag[u - 2] - bag[v - 2]) % 5 in (0, 1, 4)]
    assert sorted(layers[0] + layers[1]) == edges
    near = neighbourhoods(15, edges)
    degree = [x.bit_count() for x in near]
    assert degree[:2] == [14, 14] and max(degree[2:]) == 9
    # No three of the other 13 vertices are pairwise nonadjacent. So they need seven colours, and the two need two more.
    assert not any(all((u, v) not in edges for u, v in itertools.combinations(t, 2))
                   for t in itertools.combinations(range(2, 15), 3))
    print(f"4. K2 v C5[3,2,3,3,2]: 15 vertices, {len(edges)} edges, {planar(layers)}, needs nine colours; "
          f"two vertices of degree 14, all others at most 9")


CLONE = """0-2 0-3 0-4 0-6 0-7 0-8 0-9 0-10 0-11 0-12 0-13 0-14 0-15 0-17 0-19 1-4 1-11 1-13 1-14 2-3 2-13 3-13 3-14
4-13 5-6 5-7 5-8 5-9 6-8 6-9 7-8 7-9 7-11 9-10 9-11 10-11 10-12 10-14 11-14 12-14 13-14 15-17 15-18 15-19 15-21
15-22 16-17 16-21 16-22 17-19 17-20 17-21 17-22 18-19 18-21 19-20 19-21 20-21 21-22
| 0-16 0-18 0-20 0-21 1-2 1-3 1-5 1-6 1-7 1-8 1-9 1-10 1-12 1-22 2-4 2-5 2-6 2-14 3-4 3-5 3-6 4-5 4-6 4-14 5-22 6-7
7-10 7-12 8-9 8-10 8-11 8-12 9-12 10-13 11-12 11-13 12-13 15-16 15-20 16-18 16-19 16-20 17-18 18-20 18-22 19-22
20-22"""


def nonadjacent_large_vertices():
    layers = read_layers(CLONE)
    edges, old = sorted(layers[0] + layers[1]), read_layers(TWO_LARGE)
    b, v, a, q, y = 0, 1, 5, range(15, 22), 22
    near = neighbourhoods(23, edges)
    degree = [x.bit_count() for x in near]
    assert degree[:2] == [19, 14] and max(degree[2:]) == 9 and (b, v) not in edges
    # The K8 on q and y uses all eight colours, and b is joined to all of it except y. So y has the colour of b.
    assert all(e in edges for e in itertools.combinations([*q, y], 2)) and all((b, x) in edges for x in q)
    # So an 8-colouring would colour the graph in which y is identified with b. That contains example 4.
    merged = {tuple(sorted(b if x == y else x for x in e)) for e in edges if not set(e) & set(q)}
    assert merged == set(old[0] + old[1]) and near[y].bit_count() == 9 and near[y] >> v & near[y] >> a & 1
    print(f"5. 23 vertices, {len(edges)} edges, {planar(layers)}, needs nine colours; two nonadjacent vertices of degrees "
          f"19 and 14, all others at most 9")


FIVE = """0-3 0-6 0-7 0-9 1-3 1-5 1-13 1-14 1-15 1-16 2-3 2-4 2-10 2-11 2-12 3-4 3-6 3-7 3-8 3-9 3-10 3-11 3-12 3-13 3-15
3-16 4-5 4-7 4-8 4-9 4-10 4-12 4-13 4-14 4-15
| 0-1 0-2 0-4 0-5 0-8 0-10 0-11 0-12 0-13 0-14 0-15 0-16 1-2 1-4 1-6 1-7 1-8 1-9 1-10 1-11 1-12 2-5 2-6 2-7 2-8 2-9
2-13 2-14 2-15 2-16 3-5 3-14 4-6 4-11 4-16"""


def common_neighbours():
    layers = read_layers(FIVE)
    edges = [(u, v) for u, v in itertools.combinations(range(17), 2) if u < 5]
    assert sorted(layers[0] + layers[1]) == edges
    print(f"6. K5 joined to 12 independent vertices: 17 vertices, {len(edges)} edges, {planar(layers)}")


def small_critical_graphs():
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "validation", "lower-bound",
                          "m1-below-19", "one-missing-edge")
    out = []
    for n, count in ((15, 67), (16, 10)):
        lowest = n
        with open(os.path.join(folder, f"cores-{n}.g6")) as f:
            graphs = f.read().split()
        for g in graphs:
            assert ord(g[0]) - 63 == n
            bits = "".join(f"{ord(ch) - 63:06b}" for ch in g[1:])
            edges = [e for e, b in zip(((u, v) for v in range(n) for u in range(v)), bits) if b == "1"]
            lowest = min(lowest, max(near.bit_count() for near in neighbourhoods(n, edges)))
        assert len(graphs) == count and lowest >= 9
        out.append(f"{count} graphs on {n} vertices, maximum degree at least {lowest}")
    print("7. listed 8-critical graphs with a K7: " + "; ".join(out))


if __name__ == "__main__":
    clique_examples()
    small_example()
    chain_example()
    two_large_vertices()
    nonadjacent_large_vertices()
    common_neighbours()
    small_critical_graphs()
