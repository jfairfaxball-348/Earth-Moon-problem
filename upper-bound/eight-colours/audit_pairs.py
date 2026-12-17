"""Independent replay of the simultaneous marking test in PAIRS.md.

Use all column multisets (no assumed cover, no row symmetry), enumerate
cliques directly, then generate all injections on matched vertices. Run
with standard Python and assertions enabled.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")


def candidate_cliques(cols, p, q):
    # Columns are 1 for adjacency in this version. An arbitrary selection
    # of Q determines all P vertices complete to the selection.
    best = p
    for mask in range(1, 1 << q):
        n = mask.bit_count()
        if n + p <= best:
            continue
        s = (1 << p) - 1
        for j, col in enumerate(cols):
            if mask >> j & 1:
                s &= col
        best = max(best, n+s.bit_count())
        if best > 7:
            break
    return best


def check(cols, p, q, vertices, sevens, marks):
    allowed = [(i, j+p) for i in range(p) for j in range(q) if cols[j] >> i & 1]
    room = [10-p]*p + [10-q]*q
    for a, b in allowed:
        room[a] -= 1
        room[b] -= 1
    seven_cliques = []
    for group in sevens:
        if all((a, b) in allowed for a in group if a < p for b in group if b >= p):
            x = len(group.intersection(range(p)))
            if (p == 5 and x == 4) or (q == 5 and x == 3):
                return None
            seven_cliques.append(group)
    assert seven_cliques

    # Generate the groups
    # of equal colours by choosing the paired vertices of P then their
    # different partners in Q. The other positions get individual colours.
    pairs = p+q-7
    assignments = []
    for first in combinations(range(p), pairs):
        for second in permutations(range(p, p+q), pairs):
            matching = list(zip(first, second))
            if all(edge not in allowed for edge in matching):
                assignments.append(matching)
    assert assignments
    available = [s for s in marks if all(room[i] for i in s)
                 and not any(k <= s for k in seven_cliques)]
    budget = sum(room)
    answer = [1, 0, 0, 0]
    for size in range(1, budget//8+1):
        for profile in combinations_with_replacement(available, size):
            if sum(14 if len(s) == 7 else 8 for s in profile) > budget:
                continue
            counts = Counter(i for s in profile for i in s)
            if any(counts[i] > room[i] for i in vertices):
                continue
            assert any(all(any(i in s and j in s for i, j in mat)
                           for s in profile) for mat in assignments)
            answer[size] += 1
    return answer


def run():
    print("P Q | labelled graphs and marked profiles of lengths 0 1 2 3")
    for p, q in ((2, 5), (3, 4), (3, 5), (4, 4), (4, 5), (5, 5)):
        vertices = range(p+q)
        sevens = list(map(frozenset, combinations(vertices, 7)))
        marks = sevens + list(map(frozenset, combinations(vertices, 8)))
        totals = [0, 0, 0, 0]
        realised = 0
        for cols in combinations_with_replacement(range(2**p), q):
            mult = factorial(q)
            for n in Counter(cols).values():
                mult //= factorial(n)
            realised += mult
            if candidate_cliques(cols, p, q) != 7:
                continue
            scores = check(cols, p, q, vertices, sevens, marks)
            if scores:
                totals = [x+mult*y for x, y in zip(totals, scores)]
        assert realised == 2**(p*q)
        print(p, q, "|", *totals, flush=True)


if __name__ == "__main__":
    run()
