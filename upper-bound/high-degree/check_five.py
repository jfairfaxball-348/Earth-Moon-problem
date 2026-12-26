"""Theorems 17 and 18 of FOUR_HIGH_VERTICES.md: at most nine high vertices, and five mutually adjacent ones with at most one more.

    python3 check_five.py

Standard library only.  About half a minute.

1. The counts of edges in Theorem 17(a) and (b), for all orders and all possible numbers of edges of H.
2. The numbers in step 4 of the proof of Theorem 18.
3. A random test of steps 3 and 5 of that proof.  It builds graphs of low vertices with many overlapping K7s, no K8 and degrees at most 12
   (counting w and the other high vertices), takes some of the K7s that have at most one vertex not adjacent to w, and forms the stars.
   Then it tests the statements (a), (b), (c), gives arbitrary colours to vertices of the single and tight stars and to
   vertices that belong to no star, and checks that a colour is left for every wide star in the order of the proof.
"""
import collections
import itertools
import random
from fractions import Fraction


def few_high_vertices():
    """n: vertices of F, h and e: vertices and edges of H, which has chromatic number 4 and so at least six edges.
    In each condition the left side grows faster with n or N than the right side.  So the smallest order is enough."""
    def regular(n, h, e, classes, exits):        # n vertices in regular graphs F, and all but some of them, the exits,
        return 4 * n + classes * (n - exits) + e <= 6 * (n + h) - 12      # have a neighbour in each of the classes

    def disjoint(N, m, h, e):                    # m critical graphs with N vertices and at most 10(m - 1) open pairs
        return Fraction(27 * N - 20 * m, 7) + 4 * N - 10 * (m - 1) + e <= 6 * (N + h) - 12

    def three_classes(edges, h):                 # fewest vertices in three classes of a 4-colouring; 0, 1, 2, 3 are a K4
        return min(h - max((0, 1, 2, 3, *rest).count(c) for c in range(4))
                   for rest in itertools.product(range(4), repeat=h - 4)
                   if all((0, 1, 2, 3, *rest)[u] != (0, 1, 2, 3, *rest)[v] for u, v in edges))
    left_a, left_b = set(), set()
    for h in range(4, 40):
        for e in range(6, 6 * h - 11):
            left_a |= {(h, e, k) for k in (1, 2) if regular(17 * k, h, e, 4, 0 if k == 1 else 2)}
            left_b |= {(h, e, m) for m in range(1, 2 * h) if disjoint(17 * m, m, h, e)}
    # (a): one F without exits, or two with one exit each
    assert all(e <= 6 * h - 46 for h, e, _ in left_a)
    assert {x for x in left_a if x[0] <= 9} == {(9, 6, 1), (9, 7, 1), (9, 8, 1)}
    new = [e for e in itertools.combinations(range(9), 2) if e[1] > 3]
    assert max(three_classes(two, 9) for two in itertools.combinations(new, 2)) <= 5
    assert not regular(17, 5, 3, 3, 0)
    # (b): all vertices have a neighbour in each class if m = 1
    assert all(e < 6 * h - 40 for h, e, _ in left_b)
    assert {x for x in left_b if x[0] <= 8} == {(8, 6, 1), (8, 7, 1)}
    new = [e for e in itertools.combinations(range(8), 2) if e[1] > 3]
    assert max(three_classes([one], 8) for one in new) <= 4
    assert Fraction(27 * 17 - 20, 7) + 3 * 17 + 3 > 6 * (17 + 4) - 12
    print("Theorem 17: the counts exclude h <= 9 and at least 6h - 45 edges in (a), h <= 8 and at least 6h - 40 in (b)")


def numbers():
    """v: vertices of a class in X, and in the second kind also its candidates.  bound(n): edges of an 8-critical graph on n vertices"""
    def bound(n):
        return Fraction(27 * n - 20, 7)
    single = [21 + y + 4 * y - 6 * 7 for y in (6, 7)]
    tight = 27 + 6 + 4 * 6 - 6 * 8
    with_w = min(bound(v + 1) + 4 * v - 6 * v for v in range(8, 200))
    without_w = min(bound(v) + 4 * v - 6 * v for v in range(9, 200))
    assert min(single + [tight, with_w, without_w]) >= 9
    # no F of the second kind has all its low vertices adjacent to a2, a3, a4
    assert all(bound(v + 1) + 3 * v + 6 > 6 * (v + 4) - 12 for v in range(8, 200))
    assert all(bound(v) + 3 * v + 3 > 6 * (v + 3) - 12 for v in range(9, 200))
    # H has h = 5 or 6 vertices and at least 10 edges, so that 6|X| + 14 edges are left at most
    assert max(6 * h - 12 - 10 for h in (5, 6)) == 14
    for m in range(2, 1000):                     # D has at most 2(m - 1) pairs with N different vertices
        right = max(5 * (2 * (m - 1) - N) + min(Fraction(5 * N, 2), N * (N - 1) // 2) for N in range(max(2, m - 1), 2 * m - 1))
        assert right < 9 * m - 14 and (m > 4 or right == (1, 11, 18)[m - 2]) and (m < 5 or right <= Fraction(15 * (m - 1), 2))
    print(f"Theorem 18: open pairs of a class, before the edges to other classes: single {single}, tight {tight}, "
          f"second kind at least {float(with_w):.1f} (with w) and {float(without_w):.1f} (without w)")


class Graph:
    """low vertices 0, 1, ...; far: the vertices that are not adjacent to w"""

    def __init__(self, rng):
        self.rng, self.near, self.far = rng, [], set()

    def new(self, far):
        self.near.append(set())
        if far:
            self.far.add(len(self.near) - 1)
        return len(self.near) - 1

    def free(self, v):
        return 12 - len(self.near[v]) - (v not in self.far)

    def add_clique(self, old):
        """a new K7 on the given vertices and new ones, if this gives no K8 and no degree above 12"""
        if len(self.far & set(old)) > 1:
            return False
        need = {v: 6 - len(self.near[v] & set(old)) for v in old}
        if any(self.free(v) < need[v] for v in old):
            return False
        size = len(self.near)
        backup = [set(s) for s in self.near], set(self.far)
        far = not self.far & set(old) and self.rng.random() < .3
        clique = list(old) + [self.new(far and i == 0) for i in range(7 - len(old))]
        for u, v in itertools.combinations(clique, 2):
            self.near[u].add(v)
            self.near[v].add(u)
        if any(len(q) > 7 for q in self.cliques(8, clique)):
            self.near, self.far = backup
            assert len(self.near) == size
            return False
        return True

    def cliques(self, size, touching=None):
        """all cliques with this many vertices (that contain an edge of the last K7, if one is given)"""
        out = []

        def grow(q, rest):
            if len(q) == size:
                out.append(frozenset(q))
                return
            if len(q) + len(rest) < size:
                return
            for v in sorted(rest):
                grow(q + [v], {u for u in rest & self.near[v] if u > v})
        if touching is None:
            grow([], set(range(len(self.near))))
        else:
            region = set(touching).union(*(self.near[v] for v in touching))
            grow([], region)
        return out


def build(rng):
    g = Graph(rng)
    g.add_clique([])
    for _ in range(rng.randrange(2, 14)):
        cliques = g.cliques(7)
        q = rng.choice(cliques)
        old = rng.sample(sorted(q), rng.choice((1, 2, 2, 3, 3, 4, 5, 5, 6, 6)))
        if rng.random() < .35 and len(old) < 6:                            # also a vertex of a second K7
            other = rng.choice(cliques)
            old = list(set(old) | set(rng.sample(sorted(other), rng.randrange(1, 7 - len(old)))))
        g.add_clique(old)
    # edges to a1, ..., a4 and to vertices outside all K7s
    h, outside = {}, {}
    for v in range(len(g.near)):
        room = g.free(v)
        assert room >= 0
        h[v] = set(rng.sample(range(4), min(4, rng.randrange(room + 1))))
        outside[v] = room - len(h[v])
    return g, h, outside


def stars(family):
    """all maximal stars, as sets of K7s"""
    found = set()
    for v in set().union(*family):
        s = frozenset(q for q in family if v in q)
        z = frozenset.intersection(*s)
        found.add(frozenset(q for q in family if q & z))
    return [s for s in found if frozenset.intersection(*s)]


def test(rng, seen):
    g, h, outside = build(rng)
    family = [q for q in g.cliques(7) if len(q & g.far) <= 1 and rng.random() < .85]
    if not family:
        return
    for k in range(2, 5):                                                  # Hajnal's lemma
        for c in ([rng.sample(family, k)] if len(family) >= k else []):
            assert len(frozenset.intersection(*c)) + len(frozenset.union(*c)) >= 14
    maximal = [s for s in stars(family) if not any(s < t for t in stars(family))]
    for s in maximal:
        z = frozenset.intersection(*s)
        assert all((q in s) == bool(q & z) for q in family)
    # a cover that cannot be made smaller by leaving out a star
    cover = list(maximal)
    rng.shuffle(cover)
    for s in list(cover):
        if set(family) <= set().union(*(t for t in cover if t is not s)):
            cover.remove(s)
    star = []
    for s in cover:
        own = [q for q in s if not any(q in t for t in cover if t is not s)]
        star.append((frozenset.intersection(*s), frozenset.union(*s), own[0]))
    for (z, u, own), (z2, u2, _) in itertools.permutations(star, 2):
        assert not z & z2
        if z2 & u:                                                         # (a)
            assert z2 <= u - own and len(z) + len(z2) <= 7
    for z, u, own in star:
        assert len(z) + len(u) >= 14
        for v in z:                                                        # (b)
            assert len(g.near[v] - u) + len(h[v]) + outside[v] <= (13 if v in g.far else 12) - len(u)
        if len(z) == 1:                                                    # (c)
            assert len(u) == 13 and z <= g.far
        else:
            assert len(u) <= 12 and z - g.far
        if len(u) == 7:
            assert not any(q & u for q in family if q != own)
        if len(u) == 8:
            x, y = u - z
            assert len(z) == 6 and y not in g.near[x] and len(u - g.far) >= 6
    for (z, u, _), (z2, u2, _) in itertools.combinations([s for s in star if len(s[1]) == 8], 2):
        assert all(v in g.far and g.near[v] == z | z2 for v in u & u2)
    # arbitrary colours for the single and tight stars, and for the outside neighbours
    colour = {}
    for z, u, own in star:
        if len(u) < 9:
            colour[rng.choice(sorted(own - g.far if len(u) == 7 else z))] = rng.randrange(4)
    for z, u, own in sorted(star, key=lambda s: (len(s[1]), rng.random())):
        if len(u) < 9:
            continue
        v = rng.choice(sorted(z - g.far or z))
        inside = [x for x in colour if x in u]
        blocked = h[v] | {colour[x] for x in colour if x in g.near[v]} | {rng.randrange(4) for _ in range(outside[v])}
        assert len(blocked) <= 3, (len(z), len(u), len(inside))
        colour[v] = rng.choice(sorted(set(range(4)) - blocked))
        seen[len(z), len(u), len(inside)] += 1


def main():
    few_high_vertices()
    numbers()
    rng, seen = random.Random(18), collections.Counter()
    rounds = 40000
    for _ in range(rounds):
        test(rng, seen)
    print(f"{rounds} random graphs, {sum(seen.values())} wide stars: a colour was left for each")
    print("  (vertices in Z, in U, coloured before in U): " + ", ".join(f"{k}: {n}" for k, n in sorted(seen.items())))


if __name__ == "__main__":
    main()
