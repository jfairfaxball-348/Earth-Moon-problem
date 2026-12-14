"""Finite consistency checks for the proposed bound of 95. Python 3.9+."""
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Please run this script with assertions enabled.")


def clique(i):
    return 130*i - 22*comb(i,2)


def potential_checks():
    k = 12
    assert (k+1)*(k-2) == 130 and 2*(k-1) == 22
    assert k*(k-3) == 108 and max(2*k-6,k*k-5*k+2) == 86
    assert min(clique(i) for i in range(1,12)) == 130
    assert min(clique(i) for i in range(3,11)) == 310
    for labels in (2,11):
        assert clique(labels)-86 > 132
        assert clique(labels)-108+22 > 132
    cases = 0
    for phi in range(74,87,2):
        for tau in range(phi+44,phi+133,2):
            t = 1+(tau-phi-44)//22
            assert 1 <= t <= 5
            assert tau >= phi+22*t+22
            assert (2*tau-phi-130+21)//22 >= 2*t
            assert min(tau-86-22*t, tau-108-22*(t-1)) > 0
            cases += 1
        # Descent numerics, including the degree of the merged vertex.
        for new in range(phi+4,87,2):
            for lost in range(0,3):
                lifted = new + 130 - 22*lost
                if lifted >= phi+134:
                    assert lost == 0
                    assert lifted-130+22*5 < phi+134
        assert (216-phi-112)//22 <= (0 if phi>=84 else 1)
    for p in range(2,11):
        assert 22*(11*p-comb(p,2)+(p==10))-130*p > 142
    print(f"Label, pairing and descent inequalities passed, including {cases} potential pairs.")


def balanced(n, groups):
    a,b = divmod(n,groups)
    return (groups-b)*comb(a,2)+b*comb(a+1,2)


def local_bounds():
    for g,h,strong in product(range(12),range(12),[False,True]):
        pieces = 2 if not g else 1+g+(0 if strong else h)
        c = 0 if strong or not g else min(3*h,4*g)
        bound = 25-5*h-5*g-c
        assert balanced(11-h,pieces) >= bound
        if strong and h<=4:
            assert comb(9-h,2) >= bound
        if h==1:
            assert c <= 3*g
    # Zero gaps: close each pair of cycles under the two forced-edge rules.
    # Nonadjacent ends cannot have an M middle or two distinct middles.
    count = 0
    for a in (3,4,5):
        cycles = [list(range(a)),list(range(a,11))]
        for h in range(5):
            for R in combinations(range(11), h):
                M = set(range(11)) - set(R)
                nbr = [set() for _ in range(11)]
                for c in cycles:
                    for i,x in enumerate(c):
                        nbr[x].update({c[i-1],c[(i+1)%len(c)]})
                changed = True
                while changed:
                    changed = False
                    for x,y in combinations(range(11),2):
                        if y in nbr[x]:
                            continue
                        mid = nbr[x] & nbr[y]
                        if mid & M or len(mid)>1:
                            nbr[x].add(y)
                            nbr[y].add(x)
                            changed = True
                for c in cycles:
                    assert all(y in nbr[x] for x,y in combinations(c,2))
                assert sum(y in nbr[x] for x,y in combinations(M,2)) >= 25-5*h
                count += 1
    print(f"Piece bounds and {count} zero-gap configurations passed.")


def rotation_checks():
    # The cyclic inequality follows by summing the corresponding two-bit inequality.
    for a,b in product([0,1], repeat=2):
        assert a+b <= 1+a*b
    for size in range(3,14):
        for flags in product([0,1], repeat=size):
            assert 2*sum(flags)<=size+sum(x*flags[i-1] for i,x in enumerate(flags))
    # Model each added edge by the types at both ends and opposite faces.
    # With a low endpoint, a low opposite vertex cannot have two original spokes.
    # Marked consecutive neighbours require two low endpoints.
    for x,y,a,b in product("LMR",repeat=4):
        low_ends = (x=="L")+(y=="L")
        gap_cost = low_ends if low_ends else (a=="L")+(b=="L")
        mark_cost = (x=="R")+(y=="R") + (low_ends==2)*((a=="R")+(b=="R"))
        assert gap_cost<=2 and mark_cost<=2
    print("Rotation and added-edge charging inequalities passed.")


def aggregate():
    # Deliberately permit more parameter combinations than a real descent.
    # Directly compare the lower and upper estimates for 2e(M) on page 7.
    left = []
    tried = 0
    for depth in range(3):
        for k in range(12,95-12*depth):
            for phi in range(76+4*depth,87,2):
                if (130*k-phi)%22:
                    continue
                m = (130*k-phi)//22
                d = 12*k-2*m
                if depth==0 and d!=24:
                    continue
                for u in range(depth+1):
                    D = 6*(k+u)-12-m
                    if D<0:
                        continue
                    assert d <= 24-2*depth and D <= [0,5,10][depth]
                    z = max(0,u-1)  # at most one exceptional low at depth two
                    for q in range(k-d+1):
                        ell = d+q
                        for r in range(int(q>0), min(k-ell,q)+1):
                            inc = 12*r+q
                            for B in range(min(inc,(inc+2*D)//2)+1):
                                correction = 0 if phi>=84 or not q else (6*D if q==1 else 8*D)
                                lower = 25*(ell-z)-5*B-10*D-correction
                                upper = 2*(m-11*ell) - (inc-B)*(2 if r==1 else 1)
                                tried += 1
                                if lower <= upper:
                                    left.append((depth,k,phi,d,D,q,r,B,upper-lower))
    assert left == [(1,81,80,22,5,1,1,11,0)], left
    j,k,phi,d,D,q,r,B,slack = left[0]
    assert B>2*D and 12+q-B==2 and slack==0
    assert comb(2,2)+comb(8,2)>20
    print(f"Compared {tried:,} aggregate tuples. Sole equality before final strict step:")
    print("  (depth, order, potential, d, deficit, Q, r, B, slack) =",left[0])
    print("The zero-gap neighbour yields 29 > 20, excluding equality.")


def first_target():
    # Arithmetic for the 12-vertex Hall obstruction (page 10) and subsequent descents.
    for q in range(2,12):
        assert q-2+1+11-q < 11
        assert q+6+11-q < 2*10
        for j in range(3,10):
            assert j*(12-j) > 11+q
        assert q-2+11-q < 8*2
    for kmax in (83,71):
        assert 2*((2*kmax+86)//22) == (22 if kmax==83 else 20)
    rows = []
    for s in range(3,85):
        for deficit in range(7):
            inside = 6*s-12-deficit
            if 130*s-22*inside != 208:
                continue
            if deficit == 5:
                assert 95-s == 12 and 558-inside == 77
                continue
            assert deficit < 5
            first = s-1
            d = (2*first+78)//11
            assert 48*d-12*first > 24*deficit
            possible = []
            for k in range(12,first-12+1):
                if (2*k+82)%22:
                    continue
                d = (2*k+82)//11
                if k<=47:
                    assert 48*d-12*k > max(25+24*(d//2)-21, 25+10*(d//2))
                    if not any((2*u+86)%22 == 0 for u in range(13,k-3+1)):
                        continue
                possible.append(k)
            if possible:
                rows.append((s,95-s,deficit,inside,possible))
    assert rows == [(50,45,2,286,[36]),(61,34,3,351,[36,47]),(72,23,4,416,[36,47,58])]
    print("Order-95 necessary parameters (no graph existence inferred):")
    for row in rows:
        print(" ",row)


if __name__ == "__main__":
    potential_checks()
    local_bounds()
    rotation_checks()
    aggregate()
    first_target()
