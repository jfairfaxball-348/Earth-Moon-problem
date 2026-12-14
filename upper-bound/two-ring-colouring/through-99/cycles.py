"""Recompute the finite step via single-cycle minima and bit masks.

No imports from verify.py. Each edge insertion takes effect immediately.
"""
from itertools import product

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')


def value(word):
    n = len(word)
    adj = [(1 << ((i-1) % n)) | (1 << ((i+1) % n)) for i in range(n)]
    middle = sum(1 << i for i, label in enumerate(word) if label == 'M')
    while True:
        before = tuple(adj)
        # Visit from the P end and test all destinations, including S.
        for i, label in enumerate(word):
            if label == 'S':
                continue
            for j in range(n):
                if i == j or adj[i] & (1 << j):
                    continue
                common = adj[i] & adj[j]
                if (common & middle) or (common & (common-1)):
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
        if before == tuple(adj):
            break
    degree_sum = sum((adj[i] & middle).bit_count()
                     for i, label in enumerate(word) if label == 'M')
    assert degree_sum % 2 == 0
    transitions = sum((label == 'S') != (word[i-1] == 'S')
                      for i, label in enumerate(word))
    return 3*degree_sum + 5*transitions


def run():
    best = {}
    for n in range(3, 9):
        by_count = {}
        for word in product('MRS', repeat=n):
            k = n-word.count('M')
            if k <= 4:
                by_count[k] = min(by_count.get(k, 10**6), value(word))
        best[n] = by_count
        print('Cycle', n, [by_count[i] for i in sorted(by_count)])
    all_minima = []
    for a in (3, 4, 5):
        b = 11-a
        line = [min(x+y for i, x in best[a].items() for j, y in best[b].items()
                    if i+j == k) for k in range(5)]
        assert all(result >= 150-30*k for k, result in enumerate(line))
        all_minima.append(line)
        print('Pair', a, b, line)
    totals = list(map(min, zip(*all_minima)))
    assert totals == [150, 120, 96, 60, 38]
    print('Reconstructed minima', totals)


if __name__ == '__main__':
    run()
