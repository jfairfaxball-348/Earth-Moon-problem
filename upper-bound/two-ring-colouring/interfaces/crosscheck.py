"""Separate finite audit for the interfaces draft. No imports from the other checks."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import comb
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")


def packing():
    # Rational weights prior to integer scaling. Enumerate nondecreasing
    # slot partitions directly rather than using value recursion.
    w = {(0, 2): 0, (1, 2): 0, (2, 2): Fraction(1699, 14752)}
    for t in range(3):
        row = [0, 0, w[t, 2], Fraction(281,1844), Fraction(881,3688),
               Fraction(1211,3688), Fraction(2697,7376), Fraction(5311,12908)]
        if t == 2:
            row[3:5] = Fraction(881,3688), Fraction(8873,29504)
        for j, c in enumerate(row):
            w[t, j] = c
    x = Fraction(3587,3688)
    g = Fraction(7073,1844)
    assert (24*(1+g) > 116 and x*6 == 2+g)

    @lru_cache(None)
    def parts(n, m=7):
        if not n:
            return [()]
        return [(i,)+p for i in range(1, min(m,n)+1) for p in parts(n-i,i)]

    def pay(p, t):
        return sum(w[t, i] for i in p)

    for r in [0,2,3,4,5,6,7]:
        configs = [(pay(p,t)+2*w[t,r],t) for t in range(3)
                   for p in parts(12-t-r-int(bool(r)))]
        outer = max(v for v,t in configs)
        if r <= 3:
            assert outer <= 1
            continue
        inner = max([v for v,t in configs if t] +
                    [pay(p,0)+2*w[0,r] for p in parts(9-r)])
        assert 2*outer+(r-2)*inner <= r
        assert 206528*(outer-inner) <= 18480
        print("repeated size", r, "total", 2*outer+(r-2)*inner)
    # Walk over the actual 11 spokes and mark ends of damaged rim edges.
    for gaps in range(3):
        best = 10
        for n in (0,3,4,5):
            cycles = [range(n),range(n,11)] if n else [range(11)]
            rim = [(v, c[(j+1)%len(c)]) for c in cycles for j,v in enumerate(c)]
            for lost in combinations(range(11),gaps):
                for h in range(4):
                    for high in combinations(range(11),h):
                        sets = [{v} for v in range(11)]
                        for j,(a,b) in enumerate(rim):
                            if j not in lost and a not in high and b not in high:
                                t = sets[a]|sets[b]
                                for v in t:
                                    sets[v]=t
                        if any(len(t)>7 for t in sets):
                            continue
                        value = x*h
                        for v in range(11):
                            if v in high:
                                continue
                            # Use distinct intact flanks. This is valid even with gaps.
                            flanks = {z for j,e in enumerate(rim) if j not in lost and
                                      sets[v].intersection(e) for z in e if z in high}
                            value += w[min(2,len(flanks)),len(sets[v])]
                        best = min(best,value)
        print("gaps", gaps, "minimum scaled payment with actual flanks", 206528*best)
        assert (g-best)*206528 <= 296016*gaps


def low_profiles():
    # Use the complete multiset of high-neighbour counts at the lows. Bound
    # low-low edges by the sum of the individual remaining degree budgets.
    for n,delta_cap,need in [(11,10,45),(12,9,51),(13,10,56),(14,9,62),(15,10,67)]:
        top = 0
        for h in range(delta_cap+1):
            l = n-h
            for r in combinations_with_replacement(range(h+1),l):
                contacts = sum(r)
                maximum = r[-1]
                seven = r.count(7)
                room = sum(min(l-1,max(0,7-v)) for v in r)
                for surplus in range(delta_cap-h+1 if h else 1):
                    d = h+surplus
                    missing = max(0,h-8)
                    if maximum == 8:
                        missing = 7-surplus
                    elif maximum == 9:
                        missing = 14-2*surplus
                    elif maximum == 10:
                        missing = 21
                    z = min(comb(h,2)-missing, (11*h+d-contacts)//2)
                    if maximum <= 7 and not surplus and seven >= 3:
                        z = min(z,comb(h,2)-4)
                    if maximum == 8 and r.count(8) >= 3:
                        z = min(z,comb(h,2)-(10 if h == 8 else 9))
                    if maximum == 9 and h == 9 and r.count(9) >= 3:
                        z = min(z,19)
                    if z < 0:
                        continue
                    possible_extra = min(seven,2) if r[0] <= d-7 else 0
                    ll = (room+possible_extra)//2
                    top = max(top,z+contacts+ll-d)
        print("complete low profiles", n, "upper", top, "needed", need)
        assert top < need


if __name__ == "__main__":
    packing()
    low_profiles()
