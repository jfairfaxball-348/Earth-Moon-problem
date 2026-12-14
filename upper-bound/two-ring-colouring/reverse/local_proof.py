"""Exhaustive integer inequalities for the recolouring proof in report.pdf.

Uses no graph file, search heuristics, or nonstandard Python packages.
Run with python3 local_proof.py and assertions enabled.
"""
from itertools import product
from collections import Counter

if not __debug__:
    raise SystemExit("Use Python without -O.")

A, B, C, D = range(4)
FACES = [(0,3,2,6), (0,9,5,3), (0,4,9,7), (1,8,5,10)]
HUBS = [(v,) for v in range(6)]
RIM = (7,9,6,8,10)


def roles(singleton):
    i = RIM.index(singleton)
    a,b,c,d,e = RIM[i:] + RIM[:i]
    return HUBS + [(a,), (b,d), (c,e)]


def costs(profile, omit, rows):
    count = [0]*11
    for i, (face, numbers) in enumerate(zip(FACES,profile)):
        if i != omit:
            for v,n in zip(face,numbers):
                count[v] += n
    return [sum(count[v] for v in row) for row in rows]


def by_size(cost):
    return all(c <= i for i,c in enumerate(sorted(cost)))


def ordinary(profile, omit):
    # For A and C leave 9 as a singleton. For B leave 7 as a singleton.
    rows = roles(7 if omit == B else 9)
    f = costs(profile, omit, rows)
    ordered = sorted(f)
    assert all(ordered[i] <= i for i in range(1,9))
    if omit == B:
        # Rows 1 and 5 have disjoint actual forbidden sets by the D band.
        assert f[1] == f[5] == 1
    else:
        assert ordered[0] == 0
    # A tight set of s rows requires s costs each at least 9-s.
    for s in range(1,6):
        assert sum(c >= 9-s for c in f) < s
    inside = [c for row,c in zip(rows,f) if set(row).intersection(FACES[omit])]
    outside = [c for row,c in zip(rows,f) if not set(row).intersection(FACES[omit])]
    assert len(inside) == 4 and len(outside) == 5
    # Exclude the intersection of tight sets that would trap three colours.
    for s in range(6,10):
        for h in range(5):
            j = 9-s
            if sum(c >= j for c in inside) >= h:
                assert sum(c >= j+max(0,h-1) for c in outside) < s-h
    return ordered


def exceptional(profile):
    if any(by_size(costs(profile,D,roles(v))) for v in RIM):
        return "direct"
    if profile[:3] == ((1,1,3,3), (1,2,3,2), (1,3,1,3)):
        # The only possible Hall failure has size seven. See report.pdf.
        assert costs(profile,D,roles(8)) == [3,0,3,3,3,3,0,3,6]
        return "three-colour count"
    # Defer the neighbouring tile on one of A,B,C. Its side cannot be D.
    possible = []
    for p in (A,B,C):
        if profile[p] in [(1,3,1,3),(3,1,3,1)]:
            continue
        if sum(profile[i][0] for i in (A,B,C) if i!=p) <= 6:
            possible.append(p)
    assert possible
    # Once 0 is coloured, eight other roles fit in the eight other colours.
    assert by_size(costs(profile,D,roles(9))[1:])
    return "two tiles"


def check():
    words = [p for p in product(range(1,5),repeat=4) if sum(p)==8]
    ac = [p for p in words if p[3]>=3]
    d = [p for p in words if p[1]>=3 and p[3]>=3]
    assert (len(words),len(ac),d) == (31,9,[(1,3,1,3)])
    cases = Counter()
    maxima = [[0]*9 for _ in range(3)]
    for profile in product(ac,words,ac,d):
        for i in (A,B,C):
            maxima[i] = list(map(max,maxima[i],ordinary(profile,i)))
        cases[exceptional(profile)] += 1
    assert cases == {"direct":2483, "three-colour count":1, "two tiles":27}
    print("All",sum(cases.values()),"local profiles checked.")
    for label,row in zip("ABC",maxima):
        print("Missing",label,"  coordinate maxima",row)
    print("Missing D  ",dict(cases))


if __name__ == "__main__":
    check()
