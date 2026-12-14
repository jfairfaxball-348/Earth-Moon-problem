"""Earth–Moon example. Run with python3 earth_moon_12_to_6.py.

The two rotations below are from validation/degree11_witness.json in
jfairfaxball-348/Earth-Moon-problem at commit 4f4496a5ff83a75e508af5702e71c5292ea83896.
Each row lists the cyclic order of the neighbours of its vertex on that layer.
No packages or input files are needed. Only this one graph is tested.
"""
from itertools import combinations

if not __debug__:
    raise SystemExit("Run Python with assertions enabled.")

VERTICES = set(range(42))
ORDER = [5, 12, 19, 23, 31, 37, 7, 9, 10, 18, 30, 34, 3, 8, 13, 32,
         20, 27, 33, 35, 41, 11, 17, 25, 29, 36, 16, 24, 26, 6, 15,
         28, 14, 21, 38, 22, 2, 0, 1, 4, 39, 40]
SIX = [6, 1, 4, 2, 1, 3, 6, 6, 4, 6, 5, 4, 4, 1, 4, 2, 5, 2, 2, 4, 5,
       1, 3, 3, 5, 4, 5, 3, 6, 4, 2, 2, 3, 1, 2, 3, 5, 4, 1, 1, 2, 6]

EARTH = [
    [12, 13, 16, 14, 15],
    [12, 20, 17, 19, 18],
    [17, 23, 24, 21, 22],
    [21, 27, 28, 25, 26],
    [25, 31, 32, 29, 30],
    [29, 34, 13, 18, 33],
    [19, 22, 26, 30, 33],
    [14, 38, 37, 36, 35],
    [23, 20, 15, 35, 39],
    [27, 24, 39, 36, 40],
    [31, 28, 40, 37, 41],
    [16, 34, 32, 41, 38],
    [0, 15, 20, 1, 18, 13],
    [5, 34, 16, 0, 12, 18],
    [15, 0, 16, 38, 7, 35],
    [8, 20, 12, 0, 14, 35],
    [13, 34, 11, 38, 14, 0],
    [1, 20, 23, 2, 22, 19],
    [13, 12, 1, 19, 33, 5],
    [18, 1, 17, 22, 6, 33],
    [15, 8, 23, 17, 1, 12],
    [2, 24, 27, 3, 26, 22],
    [6, 19, 17, 2, 21, 26],
    [24, 2, 17, 20, 8, 39],
    [9, 27, 21, 2, 23, 39],
    [3, 28, 31, 4, 30, 26],
    [22, 21, 3, 25, 30, 6],
    [28, 3, 21, 24, 9, 40],
    [10, 31, 25, 3, 27, 40],
    [4, 32, 34, 5, 33, 30],
    [26, 25, 4, 29, 33, 6],
    [32, 4, 25, 28, 10, 41],
    [11, 34, 29, 4, 31, 41],
    [30, 29, 5, 18, 19, 6],
    [32, 11, 16, 13, 5, 29],
    [7, 36, 39, 8, 15, 14],
    [35, 7, 37, 40, 9, 39],
    [36, 7, 38, 41, 10, 40],
    [37, 7, 14, 16, 11, 41],
    [36, 9, 24, 23, 8, 35],
    [37, 10, 28, 27, 9, 36],
    [38, 11, 32, 31, 10, 37],
]

MOON = [
    [2, 33, 25, 34, 22, 38],
    [3, 23, 40, 24, 41, 5],
    [0, 38, 28, 18, 32, 33],
    [10, 23, 1, 5, 36, 19],
    [7, 16, 35, 9, 12, 26],
    [1, 41, 30, 21, 36, 3],
    [18, 29, 40, 13, 31, 14],
    [15, 16, 4, 26, 39, 19],
    [22, 30, 41, 24, 28, 38],
    [4, 35, 25, 33, 17, 12],
    [13, 23, 3, 19, 39, 11],
    [27, 31, 13, 10, 39, 26],
    [9, 17, 27, 26, 4],
    [6, 40, 23, 10, 11, 31],
    [17, 32, 18, 6, 31, 27],
    [21, 37, 16, 7, 19, 36],
    [37, 35, 4, 7, 15],
    [12, 9, 33, 32, 14, 27],
    [2, 28, 29, 6, 14, 32],
    [39, 10, 3, 36, 15, 7],
    [34, 37, 21, 30, 22],
    [5, 30, 20, 37, 15, 36],
    [20, 30, 8, 38, 0, 34],
    [40, 1, 3, 10, 13],
    [8, 41, 1, 40, 29, 28],
    [33, 9, 35, 34, 0],
    [11, 39, 7, 4, 12, 27],
    [14, 31, 11, 26, 12, 17],
    [24, 29, 18, 2, 38, 8],
    [28, 24, 40, 6, 18],
    [41, 8, 22, 20, 21, 5],
    [11, 27, 14, 6, 13],
    [14, 17, 33, 2, 18],
    [32, 17, 9, 25, 0, 2],
    [25, 35, 37, 20, 22, 0],
    [16, 37, 34, 25, 9, 4],
    [19, 3, 5, 21, 15],
    [20, 34, 35, 16, 15, 21],
    [28, 2, 0, 22, 8],
    [26, 11, 10, 19, 7],
    [29, 24, 1, 23, 13, 6],
    [24, 8, 30, 5, 1],
]


def planar_layer(rows):
    """Face orbits of a connected orientable rotation give a sphere if V-E+F=2."""
    assert len(rows) == 42
    for v, row in enumerate(rows):
        assert len(row) == len(set(row)) and set(row) <= VERTICES - {v}
        assert all(v in rows[u] for u in row)
    reached = {0}
    for _ in range(41):
        reached |= {u for v in reached for u in rows[v]}
    assert reached == VERTICES
    darts = {(u, v) for u, row in enumerate(rows) for v in row}
    edges = {(u, v) for u, v in darts if u < v}
    faces = 0
    while darts:
        start = edge = next(iter(darts))
        while edge in darts:
            darts.remove(edge)
            u, v = edge
            edge = (v, rows[v][rows[v].index(u) - 1])
        assert edge == start
        faces += 1
    assert len(rows) - len(edges) + faces == 2
    return edges


earth, moon = planar_layer(EARTH), planar_layer(MOON)
assert earth.isdisjoint(moon) and len(earth) == len(moon) == 120
edges = earth | moon
adj = [set(a + b) for a, b in zip(EARTH, MOON)]
print("Verified two disjoint planar layers on 42 vertices with 120 edges each.")

assert sorted(ORDER) == list(range(42))
greedy = {}
for v in ORDER:
    used = {greedy[w] for w in adj[v] if w in greedy}
    greedy[v] = min(set(range(1, 43)) - used)
assert set(greedy.values()) == set(range(1, 13))
assert all(greedy[u] != greedy[v] for u, v in edges)
pairs = {tuple(sorted((greedy[u], greedy[v]))) for u, v in edges}
assert len(pairs) == 66
print("First-fit used 12 colours. All 66 pairs of classes have a crossing edge.")


def bipartite(vertices):
    side = {}
    for root in vertices:
        if root in side:
            continue
        side[root] = 0
        stack = [root]
        while stack:
            v = stack.pop()
            for u in adj[v] & vertices:
                if u not in side:
                    side[u] = 1 - side[v]
                    stack.append(u)
                elif side[u] == side[v]:
                    return False
    return True


triples = [t for t in combinations(range(1, 13), 3)
           if bipartite({v for v in VERTICES if greedy[v] in t})]
assert len(triples) == 88 and (6, 9, 10) in triples
print("88 of the 220 triples can be recoloured with two colours.")
assert len(SIX) == 42 and set(SIX) == set(range(1, 7))
assert all(SIX[u] != SIX[v] for u, v in edges)
print("Verified a proper six-colouring on all 240 edges.")

# In any five-colouring this clique uses all five colours. Renaming them
# lets us fix the clique in advance without losing any possible solution.
clique = (7, 14, 15, 16, 35)
assert all(v in adj[u] for u, v in combinations(clique, 2))
palette = set(range(5))


def five_colourable(colour):
    if len(colour) == 42:
        return True
    left = VERTICES - colour.keys()
    available = {v: palette - {colour[u] for u in adj[v] if u in colour}
                 for v in left}
    # This order only selects the next vertex. Try every legal colour,
    # and return False on an empty set, which is a dead end.
    v = min(left, key=lambda w: (len(available[w]), -len(adj[w] & left), w))
    return any(five_colourable({**colour, v: c}) for c in available[v])


assert not five_colourable(dict(zip(clique, range(5))))
print("Exhaustive search ruled out five colours. The chromatic number is six.")
