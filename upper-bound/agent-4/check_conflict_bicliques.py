"""Exact signed certificates for the K5,5 candidate-conflict exclusion."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement

TABLE = '''
11111 11111 3333333310 180
11111 1112 3333333302 -180
11111 113 3333333025 -150
11111 122 3333333402 70
11111 14 3333330256 50
11111 23 3333334025 60
11111 5 3333302567 10
1112 1112 3333433302 93
1112 113 3333433025 75
1112 122 3333433402 -32
1112 14 3333430256 -21
1112 23 3333434025 -27
1112 5 3333402567 -3
113 113 3334533025 25
113 122 3334533402 -8
113 14 3334530256 -4
113 23 3334534025 -7
122 122 3343433402 15
122 14 3343430256 9
122 23 3343434025 12
122 5 3343402567 1
14 23 3345634025 1
23 23 3434534025 3
'''


def partitions(n, lo=1):
    if n == 0:
        yield ()
    for j in range(lo, n + 1):
        for tail in partitions(n-j, j):
            yield (j,) + tail


def graph(a, b):
    edges = {(i, j) for i in range(5) for j in range(5, 10)}
    k = 0
    for s in a+b:
        edges.update(combinations(range(k, k+s), 2))
        k += s
    assert k == 10
    return sorted(edges)


def coefficient(edges, target):
    n = len(target)
    adj = [0]*n
    for i, j in edges:
        assert i < j
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    assert sum(target) == len(edges)
    assert all(0 <= t <= x.bit_count()-2 for t, x in zip(target, adj))

    @lru_cache(None)
    def rec(mask, t):
        if not mask:
            return int(not any(t))
        vs = [i for i in range(n) if mask >> i & 1]
        if any(t[i] < 0 or t[i] > (adj[i] & mask).bit_count() for i in vs):
            return 0
        v = min(vs, key=lambda i: (adj[i] & mask).bit_count())
        ns = [i for i in vs if adj[v] >> i & 1]
        ans = 0
        # Select factors contributing x_v; the remaining factors contribute x_u.
        for chosen in combinations(ns, t[v]):
            chosen = set(chosen)
            uexp = list(t)
            uexp[v] = 0
            parity = 0
            for u in ns:
                if u in chosen:
                    parity += u < v
                else:
                    uexp[u] -= 1
                    parity += u > v
            ans += (-1 if parity % 2 else 1)*rec(mask ^ (1 << v), tuple(uexp))
        return ans

    return rec((1 << n)-1, tuple(target))


def main():
    expected = {tuple(sorted((a, b))) for a, b in combinations_with_replacement(list(partitions(5)), 2)
                if max(a)+max(b) <= 7}
    observed = set()
    for line in TABLE.strip().splitlines():
        a, b, t, c = line.split()
        a, b, t = (tuple(map(int, s)) for s in (a, b, t))
        pair = tuple(sorted((a, b)))
        assert pair not in observed
        observed.add(pair)
        assert len(t) == 10 and int(c) != 0
        actual = coefficient(graph(a,b), t)
        assert actual == int(c), (a, b, t, actual, c)
        print(a, b, actual)
    assert observed == expected and len(observed) == 23
    print('PASS: all 23 allowed unordered partition pairs certified.')


if __name__ == '__main__':
    main()
