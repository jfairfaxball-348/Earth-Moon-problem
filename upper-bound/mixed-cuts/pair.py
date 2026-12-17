"""Upper bounds on the probability of an incompatible pair or triangle."""
from fractions import Fraction
from math import comb


def joint(q, a, b, c, d, size):
    """Two vertices with outside degrees (a,b) and (c,d).

    The remaining graph has size 2 or 3. On A fix available sets U and V.
    Draw a uniformly random image P,Q of the two available B sets.
    Only their intersection size on each side matters.
    """
    u, v, p, r = (q - x for x in (a, c, b, d))
    masks = [[], []]
    for x in range(1 << q):
        if x.bit_count() == p:
            masks[0].append(x)
        if x.bit_count() == r:
            masks[1].append(x)
    high = Fraction(-1)
    for i in range(max(0, u+v-q), min(u, v)+1):
        U = (1 << u) - 1
        V = ((1 << v) - 1) << (u-i)
        total = [0] * (q+1)
        hits = total.copy()
        for P in masks[0]:
            X = U & P
            for Q in masks[1]:
                j = (P & Q).bit_count()
                total[j] += 1
                Y = V & Q
                if min(X.bit_count(), Y.bit_count()) < size-1 or (
                        X == Y and X.bit_count() == size-1):
                    hits[j] += 1
        for j in range(max(0, p+r-q), min(p, r)+1):
            assert total[j] == comb(q, p)*comb(p, j)*comb(q-p, r-j)
            rate = Fraction(q*hits[j], total[j])
            if rate > high:
                high, arg = rate, (i, j)
    return high, arg


if __name__ == '__main__':
    # Profiles reaching cut 19 or above after the single-vertex estimate.
    for m, a, b, c, d in ((2, 3, 8, 6, 5), (2, 4, 7, 7, 4), (3, 3, 7, 7, 3)):
        value, arg = joint(11, a, b, c, d, m)
        print(m, (a, b), (c, d), value, arg)
        assert value < 11 - 2*(7-m)
