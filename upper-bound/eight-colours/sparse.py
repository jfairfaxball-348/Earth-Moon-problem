"""Verify SPARSE.md, also rechecking INDEPENDENT.md with weaker bounds."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import factorial, prod


@cache
def rainbow(r):
    """Inclusion-exclusion using numbers of sites avoiding each symbol."""
    top = 0
    for mult in product(range(r+1), repeat=6):
        if sum(mult) != r or tuple(sorted(mult)) != mult:
            continue
        # Coefficients of product (1 - m*x).
        poly = [1]
        for m in mult:
            if m:
                poly = [a-b*m for a, b in zip(poly+[0], [0]+poly)]
        top = max(top, sum(n*factorial(6-i) for i, n in enumerate(poly)))
    return F(top, factorial(6-r)*5**r)


UNIT = F(3, 100)
SINGLE = 1+8*UNIT
DOUBLE = 1+7*UNIT


def rows():
    yield 'pair', 2, 6
    for r in range(1, 6):
        yield 'clique', 9-r, r
        yield 'leaf', 8-r, r


def estimates(t, r):
    # Raise probabilities to power p, using (j!)**p <= (p!)**j.
    for full in range(r+1):
        p = r-full
        if t > 2 and not p:
            continue
        for doubles in range(p*(t//2)+1 if t > 2 else 1):
            singles = p*t - 2*doubles
            add = singles+doubles-p
            cost = [2]*doubles + [1]*singles + [t]*full
            exponent = p or 1
            prob_exp = (rainbow(r)/5**add)**exponent*factorial(p)**add
            yield (t, r, p, singles+doubles), cost, prob_exp, exponent


def charge(cost):
    return prod(1+(9-a)*UNIT for a in cost)


def good(data, extra=(), factor=1):
    _, cost, prob, power = data
    charges = cost+list(extra)
    mu = UNIT*min(charges)
    return prob*(factor*(mu+charge(charges)))**power < mu**power


def link(data):
    (_, _, p, _), cost, _, _ = data
    if p == 1:
        assert cost.count(2) >= 1
        return [2, 2 if cost.count(2) >= 2 else 1], F(1, 5)
    assert p == 2 and cost.count(2) == 4 and 1 not in cost
    return [2]*3, F(2, 5)


def main():
    print('rainbow', ' '.join(str(rainbow(i)) for i in range(1, 7)))
    limit = F(129, 1000)
    hard = []
    plain = touched = 0
    for kind, t, r in rows():
        for data in estimates(t, r):
            shape, cost, prob, power = data
            plain += 1
            if not good(data):
                assert kind == 'leaf'
                hard.append(data)
            assert prob*charge(cost)**power <= limit**power
        if r >= 2:
            for _, cost, prob, power in estimates(t, r-1):
                touched += 1
                assert prob*charge(cost)**power <= (t*limit)**power
    edge_leaf = rainbow(6)*SINGLE**6
    assert edge_leaf <= limit
    pairs = list(combinations_with_replacement(hard, 2))
    for a, b in pairs:
        assert good(a, *link(b)) or good(b, *link(a))
    print('comparisons', plain, 'needing two leaves', len(hard), 'pairs', len(pairs))
    print('full centre comparisons', touched, 'plus the degree-one test')
    print('centre charge at most', limit, 'per incidence')
    print('extra edge charge', SINGLE**2/5)
    assert 3*SINGLE**2 < 5 and 7*limit < 1
    print('PASS')


if __name__ == '__main__':
    main()
