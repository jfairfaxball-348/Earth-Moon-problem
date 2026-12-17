"""Generate and check the small joins forced by conflict bicliques."""
from functools import lru_cache
from itertools import combinations, permutations
from collections import Counter


def subsets(n):
    return list(combinations(range(n), 2))


def graphs(n):
    pairs = subsets(n)
    unseen = set(range(1 << len(pairs)))
    maps = [[1 << pairs.index(tuple(sorted((p[i], p[j]))))
             for i, j in pairs] for p in permutations(range(n))]
    for key in range(1 << len(pairs)):
        if key not in unseen:
            continue
        chosen = [k for k in range(len(pairs)) if key >> k & 1]
        unseen.difference_update(sum(row[i] for i in chosen) for row in maps)
        yield key, [pairs[i] for i in chosen]
    assert not unseen


def clique(n, edges):
    for k in reversed(range(1, n + 1)):
        for group in combinations(range(n), k):
            if all(edge in edges for edge in combinations(group, 2)):
                return k
    raise AssertionError


def join(a, b, first, second):
    return sorted(list(first) + [(i+a, j+a) for i, j in second]
                  + [(i, j+a) for i in range(a) for j in range(b)])


def targets(bounds, excess):
    if excess < 0:
        return
    if not bounds:
        if excess == 0:
            yield ()
        return
    for d in range(min(bounds[0], excess) + 1):
        for tail in targets(bounds[1:], excess - d):
            yield (bounds[0]-d,) + tail


def find(n, edges):
    cap = [-2]*n
    for x,y in edges:
        cap[x] += 1
        cap[y] += 1
    # Direct multiplication, trimming terms over the caps at once.
    if sum(cap) < len(edges):
        return
    terms = {(0,)*n: 1}
    for x, y in edges:
        new = Counter()
        for t, c in terms.items():
            if t[x] < cap[x]:
                new[t[:x]+(t[x]+1,)+t[x+1:]] += c
            if t[y] < cap[y]:
                new[t[:y]+(t[y]+1,)+t[y+1:]] -= c
        terms = {t:c for t,c in new.items() if c}
    if terms:
        t = max(terms)
        return ''.join(map(str,t)), terms[t]


def cases(a, b):
    for x, e in graphs(a):
        for y, f in graphs(b):
            if clique(a, e) + clique(b, f) > 6:
                continue
            if b == 5 and x == 3:
                continue
            yield x, y, join(a, b, e, f)


if __name__ == '__main__':
    for a, b in ((3,5), (3,4)):
        exceptions = {}
        for x, y, edges in cases(a,b):
            if not find(a+b,edges):
                exceptions.setdefault(x, []).append(y)
        print(a,b,exceptions)
