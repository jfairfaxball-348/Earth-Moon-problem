"""Second implementation of the local numerical checks on pp. 4, 18 and 21.

No imports from the primary verifier. Find connected components on the two
cycles directly, and enumerate every multiset of affordable clique charges.
"""
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def cycles():
    total = 0
    for size in (3, 4, 5):
        first, second = list(range(size)), list(range(size, 11))
        edges = [(a, b) for ring in (first, second)
                 for a, b in zip(ring, ring[1:]+ring[:1])]
        for k in range(5):
            for sites in combinations(range(11), k):
                runs = [{i} for i in range(11) if i not in sites]
                for x, y in edges:
                    if x in sites or y in sites:
                        continue
                    left = next(group for group in runs if x in group)
                    right = next(group for group in runs if y in group)
                    if left != right:
                        left.update(right)
                        runs.remove(right)
                count = sum(comb(len(group), 2) for group in runs)
                for mask in range(1 << k):
                    high = {i for j, i in enumerate(sites) if mask >> j & 1}
                    across = set(sites)-high
                    changes = sum((x in across) != (y in across) for x, y in edges)
                    margin = 2*count+3*changes-50+10*k+6*len(high)
                    assert margin >= 0
                    if not high and changes and any(x in across and y in across for x, y in edges):
                        assert margin > 4
                    total += 1
    assert total == 20529
    print('Rotation placements checked via connected components', total)


def packs(budget, types, start=0):
    yield 0
    for j in range(start, len(types)):
        cost, value = types[j]
        if cost <= budget:
            for score in packs(budget-cost, types, j):
                yield score+value


def payments():
    rows = ((0, 0, 20, 33, 60, 87, 100),
            (0, 0, 20, 33, 62, 87, 100),
            (20, 28, 42, 60, 62, 87, 100))
    for i, row in enumerate(rows):
        types = [(s-1+u, u*value) for s, value in enumerate(row, start=1)
                 for u in range(1, min(s, 2)+1)]
        values = list(packs(12-i, types))
        assert max(values) == (240, 220, 240)[i]
        print('Row, affordable multisets, maximum payment doubled', i, len(values), max(values))


if __name__ == '__main__':
    cycles()
    payments()
