"""Combinatorial cross-checks of EIGHT.md and EQUALITY.md.

Requires standard Python 3.10+ with assertions. No graph databases.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("Enable assertions")


def endpoint_stars(u, v):
    """Missing pairs between endpoints u,v and the outside four sites."""
    for a, b in product(range(16), repeat=2):
        if a and b and (a | b).bit_count() > 1:
            continue
        yield tuple((1 << i) | (16 << j) for i, bits in ((u, a), (v, b))
                    for j in range(4) if bits >> j & 1)


def size_two():
    # Normalise two disjoint edges to (0,1) and (2,3).
    # The other four sites must be independent in the missing graph.
    # If two edges cross disjointly from a pair of endpoints to the
    # outside four, those edges and the other fixed pair give size three.
    extra = (5, 9, 6, 10)
    inside = [(3, 12) + tuple(e for j, e in enumerate(extra) if mask >> j & 1)
              for mask in range(16)]
    first, second = list(endpoint_stars(0, 1)), list(endpoint_stars(2, 3))
    assert len(first) == len(second) == 35
    weights = Counter()
    cases = mandatory = missed = on_four = 0
    for a, b, c in product(first, second, inside):
        edges = a+b+c
        choices = [(i, j) for i, j in combinations(edges, 2) if not i & j]
        if any(not (i | j) & e for i, j in choices for e in edges):
            continue
        f = len(edges)
        assert f <= 13
        cases += 1
        # There are 210 labelled two-edge matchings, each graph counted
        # as often as it has such matchings.
        weights[f] += Fraction(210, len(choices))
        forced = set.intersection(*(set(p) for p in choices))
        if forced:
            mandatory = max(mandatory, f)
            assert f <= 8
        union = 0
        for i, j in choices:
            union |= i | j
        if union.bit_count() == 4:
            on_four = max(on_four, f)
            assert f <= 6
        extendible = {e for p in choices for e in p}
        for out in combinations(range(8), 2):
            pair = sum(1 << i for i in out)
            if any(not e & pair for e in extendible):
                continue
            if any(not e & pair for e in edges):
                missed = max(missed, f)
                assert f <= 6
    assert all(w.denominator == 1 for w in weights.values())
    print("Fixed-matching candidates", 16*35**2, "matching number two", cases)
    print("Labelled graphs by edge count",
          {f: int(weights[f]) for f in sorted(weights)})
    print("Total labelled with matching number two", int(sum(weights.values())))
    print("Maximum edges with a mandatory pair", mandatory)
    print("Maximum edges with all matchings confined to four sites", on_four)
    print("Maximum edges with an unhit six-set containing a pair", missed)


def arithmetic():
    # Probabilities bound failure on a single four-clique or a tree
    # with at least two leaf cliques. Check the incidence tradeoff.
    for n, k in ((7, 2), (8, 3)):
        single = Fraction(1, 1 + 2*(5-k))
        tree = max(Fraction(1, 1 + 5-k), Fraction(1, 1 + 2*(4-k)))
        worst = max(s*single + t*tree for s in range(4) for t in range(3)
                    if 20*s + 32*t <= 9*n)
        assert worst < 1
        print("Positions", n, "pairs", k, "failure bound", worst)
    # For seven sites these use both double contacts in a four-clique.
    # EIGHT.md uses only one, so check the stated weaker bounds too.
    assert max(Fraction(s, 4) + Fraction(t, 3) for s in range(4)
               for t in range(3) if 20*s+32*t <= 63) < 1


if __name__ == "__main__":
    size_two()
    arithmetic()
