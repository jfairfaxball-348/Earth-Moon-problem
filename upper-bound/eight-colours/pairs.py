"""Finite step of PAIRS.md. Standard Python 3.10+, assertions required."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")


def subsets(items, size):
    return (sum(1 << v for v in subset) for subset in combinations(items, size))


def graphs(p, q):
    """Missing pairs across P,Q. Place a cover of size p+q-7 first.

    Order the vertices outside the cover on each side by their sets of
    neighbours inside it. All missing pairs within the cover are free.
    """
    r = p + q - 7
    for a in range(r + 1):
        b = r - a
        left = combinations_with_replacement(range(2**b), p-a)
        right = combinations_with_replacement(range(2**a), q-b)
        for x, y, internal in product(left, right, range(2**(a*b))):
            cols = [sum(((internal >> (i*b+j)) & 1) << i for i in range(a))
                    + sum(((v >> j) & 1) << (i+a) for i, v in enumerate(x))
                    for j in range(b)]
            yield tuple(sorted(cols + list(y)))


def representatives(p, q):
    """Remove row and column relabellings. Compute number of labelled tables."""
    remaining = set(graphs(p, q))
    tables = [tuple(sum(((v >> i) & 1) << k for i, k in enumerate(perm))
                    for v in range(1 << p)) for perm in permutations(range(p))]
    while remaining:
        cols = remaining.pop()
        orbit = {tuple(sorted(row[c] for c in cols)) for row in tables}
        remaining.difference_update(orbit)
        weight = len(orbit) * factorial(q)
        for count in Counter(cols).values():
            weight //= factorial(count)
        yield cols, weight


def possible_assignments(p, q, cols):
    """Return None for rejected graphs or the profile counts by length."""
    m = p + q
    edges = [(1 << i) | (1 << (p+j)) for j, col in enumerate(cols)
             for i in range(p) if col >> i & 1]
    matchings = [pairs for pairs in combinations(edges, m-7)
                 if sum(pairs).bit_count() == 2*(m-7)]
    if not matchings:
        return None
    cliques = [s for s in subsets(range(m), 7) if all(s & e != e for e in edges)]
    assert cliques
    for side, size in [((1 << p)-1, p), (((1 << q)-1) << p, q)]:
        if size == 5 and any((s & side).bit_count() == 4 for s in cliques):
            return None
    cap = tuple(10-m+sum(e >> i & 1 for e in edges) for i in range(m))
    budget = sum(cap)
    assert budget <= 30
    rows = []
    for size, cost in ((7, 14), (8, 8)):
        for s in subsets(range(m), size):
            if any(s & c == c for c in cliques):
                continue
            uses = tuple(s >> i & 1 for i in range(m))
            good = sum(1 << j for j, pairs in enumerate(matchings)
                       if any(e & s == e for e in pairs))
            rows.append((cost, uses, good))
    counts = [0]*4

    def extend(start, left, space, common, depth):
        assert common and depth <= 3, (p, q, cols, depth)
        counts[depth] += 1
        for j in range(start, len(rows)):
            cost, uses, good = rows[j]
            if cost > left:
                continue
            after = tuple(x-y for x, y in zip(space, uses))
            if min(after) >= 0:
                extend(j, left-cost, after, common & good, depth+1)
    extend(0, budget, cap, (1 << len(matchings))-1, 0)
    return counts


def other_bounds():
    # k=6 or 7, upper bounds for the number of available incidences
    # by covering all missing pairs with m-k sites of cross-degree <=5.
    for k, bound in [(6, 40), (7, 30)]:
        for m in range(k, 11):
            assert m*(10-m)+10*(m-k) <= bound
    # Forcing or avoiding a pair can use one additional colour.
    # In the only eight-colour case there are few exterior incidences.
    for m in range(8, 11):
        assert 16-m > 30-28
    # Large leaves in FIVE.md and the mixed cases there.
    for a, b in combinations_with_replacement((5, 6, 7), 2):
        need = 8+a*(7-a)+b*(7-b)
        small = (a+b+1)//2
        assert small > 5 or need > 45-7*small
        assert small > 6 or need > 48-6*max(small, (b+1)//2+1)
    for a in (5, 6, 7):
        assert 20+a*(7-a) > max(45-7*((a+1)//2), 48-6*((a+1)//2+1))
    assert 14+8+8 == 30 and 4*8 > 30


def main():
    other_bounds()
    print("P Q | types | labelled graphs and marked profiles of lengths 0 1 2 3")
    for p in range(2, 6):
        for q in range(p, 6):
            if p+q < 7:
                continue
            acc = [0]*4
            types = 0
            for cols, weight in representatives(p, q):
                c = possible_assignments(p, q, cols)
                if c is not None:
                    types += 1
                    for i in range(4):
                        acc[i] += weight*c[i]
            print(p, q, "|", types, "|", *acc)


if __name__ == "__main__":
    main()
