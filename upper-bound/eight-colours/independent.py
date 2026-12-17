"""Check the finite inequalities in INDEPENDENT.md using rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
from math import factorial, prod

C = F(3, 100)


def rainbow(r):
    # Missing colours in the five-lists, up to reordering the r positions.
    assignments = list(permutations(range(6), r))
    top = max(sum(all(x != y for x, y in zip(skip, row)) for row in assignments)
              for skip in combinations_with_replacement(range(6), r))
    return F(top, 5**r)


def shapes():
    # Two representatives for any degree-two case.
    for t, r in [(2, 6)] + [(t, 8-t) for t in range(3, 8)] + [
            (t, 9-t) for t in range(4, 9)]:
        for p in range(int(t > 2), r+1):
            start = 2*p if t == 2 else (t+1)//2*p
            for n in range(start, t*p+1):
                yield t, r, p, n


def leaf(shape, rates):
    t, r, p, n = shape
    # n-p new partial sites after revealing a first row.
    if p:
        blocks, extra = divmod(n-p, p)
        ways = factorial(p)**blocks * factorial(extra)
    else:
        ways = 1
    prob = rates[r]*F(ways, 5**(n-p))
    cost = [t]*(r-p) + [2]*(t*p-n) + [1]*(2*n-t*p)
    assert len(cost) == r-p+n and sum(cost) == t*r
    return prob, cost


def ratio(prob, cost):
    mu = C*min(cost)
    return prob*(mu+prod(1+C*(9-a) for a in cost))/mu


def paired(first, second, rates):
    prob, cost = leaf(first, rates)
    t, _, p, n = second
    doubles = t*p-n
    if p == 1:
        assert n >= 2 and doubles >= 1
        return ratio(prob/5, cost+[2, min(doubles, 2)])
    assert p == 2 and n == doubles == 4
    return ratio(2*prob/5, cost+[2, 2, 2])


def main():
    rates = {r: rainbow(r) for r in range(1, 7)}
    print('rainbow', ' '.join(str(v) for v in rates.values()))
    tests = [(ratio(*leaf(s, rates)), s) for s in shapes()]
    hard = sorted(s for a, s in tests if a > 1)
    assert all(t+r == 8 and t > 2 for t, r, _, _ in hard)
    print('one-block tests', len(tests), 'requiring a second leaf', len(hard))
    for s in hard:
        print(' ', s)
    single = max((a, s) for a, s in tests if a <= 1)
    pairs = [(min(paired(s, u, rates), paired(u, s, rates)), s, u)
             for s, u in combinations_with_replacement(hard, 2)]
    double = max(pairs)
    assert single[0] < 1 and double[0] < 1
    print('largest passing one-block ratio', single[0], single[1])
    print('two-leaf tests', len(pairs))
    print('largest two-leaf ratio', double[0], double[1:])
    print('PASS')


if __name__ == '__main__':
    main()
