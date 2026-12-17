"""Exact bounds for DISJOINT.md. All permanent factors raised to power 60."""
from fractions import Fraction as F
from functools import cache
from math import factorial as fact, prod

POWER = 60
C = F(3, 100)
S = F(295, 1000)
D = F(236, 1000)
TWO = F(26, 100)


@cache
def row_term(a, secure, paired):
    # k is the size before enforcing edges internal to the exposed row.
    values = []
    for k in range(4+secure+paired, 7):
        budget = 3+k-paired
        if budget < a:
            continue
        v = ((1+C*(budget-a))/k)**POWER * fact(k)**(POWER//k)
        if paired:
            v *= F(k, k-1)**(POWER//2)
        values.append(v)
    return max(values, default=0)


def row(sites, prescribed=False):
    # The matching internal to the row leaves at least one singleton at odd size.
    free = [row_term(a, z, 0) for a, z in sites]
    best = [max(f, row_term(a, z, 1)) for f, (a, z) in zip(free, sites)]
    result = prod(best)
    if len(sites) % 2:
        result *= max(f/b for f, b in zip(free, best))
    if not prescribed:
        u = 6-len(sites)
        result *= F(fact(6)**(POWER*u//6), fact(u)**POWER)
    return result


def all_shapes():
    for t, r in [(2, 6)] + [(t, 8-t) for t in range(3, 8)] + [
            (t, 9-t) for t in range(4, 9)]:
        for p in range(0 if t == 2 else max(1, r-2), r+1):
            start = 2*p if t == 2 else (t+1)//2*p
            for n in range(start, t*p+1):
                yield t, r, p, n


def weighted_bound(t, r, p, n):
    single, double = 2*n-t*p, t*p-n
    mu = C*min([t]*(r-p) + [1]*single + [2]*double)
    b, h = divmod(n-p, p) if p else (0, 0)
    ways = fact(p)**b * fact(h)
    values = []
    for s in range((single+t-1)//t, min(p, single)+1):
        d = p-s
        if d > double:
            continue
        sites = [(t, 0)]*(r-p)+[(1, 0)]*s+[(2, 1)]*d
        first = row(sites)
        value = first*(ways*S**(single-s)*D**(double-d))**POWER
        if n == t*p and r == p:
            value = min(value, first*row(sites, True)**(t-1))
        values.append(value)
    return max(values), mu


def decimal_ceiling(value, places=6):
    # Smallest m/10**places with (m/10**places)**POWER >= value.
    scale = 10**places
    lo, hi = 0, scale
    while F(hi, scale)**POWER < value:
        hi *= 2
    while hi-lo > 1:
        m = (lo+hi)//2
        if F(m, scale)**POWER < value:
            lo = m
        else:
            hi = m
    return f'{hi//scale}.{hi%scale:0{places}d}'


def main():
    assert max((1+C*(3+k-1))/k for k in range(4, 7)) == S
    assert max((1+C*(3+k-2))/k for k in range(5, 7)) == D
    tests, hard = [], {}
    for shape in all_shapes():
        val, mu = weighted_bound(*shape)
        ratio = val*((1+mu)/mu)**POWER
        if ratio >= 1:
            hard[shape] = val
        else:
            tests.append((ratio, shape))
    # Pair of full leaf triangles, with at most two repeated sites.
    for unshared in (4, 5, 6):
        assert row([(2, 0)]*unshared, True) <= TWO**POWER
    for shape, val in sorted(hard.items()):
        print('second leaf needed', shape, 'weighted probability <=', decimal_ceiling(val))
        t, r, p, n = shape
        if t == 2:
            assert r == 6 and p == n == 0
        else:
            assert r+t == 8
            if t in (3, 4):
                assert n == 2*p
                assert fact(p)*(D*(1+C*(11-t)))**p <= TWO
            else:
                assert t in (5, 6) and p == 1 and n == 3
                assert D**2*(1+8*C) <= TWO
        assert val*(TWO*(1+C)/C)**POWER < 1
    print('comparisons', len(tests)+len(hard), 'single', len(tests), 'paired', len(hard))
    print('largest single ratio <=', decimal_ceiling(max(tests)[0]), max(tests)[1])
    print('paired ratios <=', decimal_ceiling(max(hard.values())*(TWO*(1+C)/C)**POWER))
    print('PASS')


if __name__ == '__main__':
    main()
