"""Integer checks for the overlap note. No third-party imports or file input."""

from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

LO = (0, 0, 0, 89, 303, 326, 337, 348, 423)
HI = (0, 0, 140, 250, 304, 326, 337, 348, 423)
W = (LO, LO, HI)
PAY = 940
GOAL = 3643
GAP = 1500


def capacity(t):
    w = W[t]
    assert tuple(sorted(w)) == w

    @lru_cache(None)
    def single(n):
        return max([0] + [w[s] + single(n - s) for s in range(1, min(n, 8) + 1)])

    limit = 12 - t
    return max(single(limit),
               max(2*w[s] + single(limit-s-1) for s in range(2, 9)))


def pieces(word):
    if 'X' in word:
        pos = word.index('X')
        word = word[pos:] + word[:pos]
    return [len(x) for x in word.split('X') if x]


def rotations():
    assert [capacity(t) for t in range(3)] == [1000, 978, 1000]
    print("Site capacities", [capacity(t) for t in range(3)])
    assert 4*PAY >= GOAL and 3*GAP >= GOAL
    assert 6*PAY <= 1000+4643
    # From q=2 onwards compare with the unrounded upper bound.
    assert 7*PAY <= 1000+2*4643 and PAY < 2*4643
    for a in range(6, 12):
        for t in (1, 2):
            m = a+1-t
            if m <= 8:
                assert (22*(comb(m, 2)+m*(11-a)) <= 130*m) == ((a, t) == (9, 2))
    for h in (0, 1):
        assert (7-h)*LO[7-h] + (2+h)*PAY >= GOAL
    minima = [10000]*4
    tested = 0
    for a in (0, 3, 4, 5):
        for word in map(''.join, product('MX', repeat=11)):
            k = word.count('X')
            if k >= 4:
                continue
            tested += 1
            runs = [(min(r.count('X'), 2), s)
                    for r in (word[:a], word[a:]) for s in pieces(r)]
            if any(s > 8 for t, s in runs):
                continue
            assert sum(s for t, s in runs) == 11-k
            paid = k*PAY+sum(s*W[t][s] for t, s in runs)
            minima[k] = min(minima[k], paid)
    assert minima == [3648, 3643, 3643, 3647]
    print("Intact rotations", tested, "minima", minima)
    for g in (1, 2):
        ans = min(k*PAY+sum(s*LO[s] for s in p)
                  for k in range(4)
                  for p in combinations_with_replacement(range(9), 1+g+k)
                  if sum(p) == 11-k)
        assert ans == [0, 2147, 1474][g] and ans >= GOAL-g*GAP
        print("Gaps", g, "minimum", ans)
    assert 4643 == 1000+GOAL and 4643-PAY == 3703
    assert 4880 == 2*(PAY+GAP)
    assert 2*4643-4880 == 4406 and 24*4643 == 111432


def gallai(j, n):
    assert j+2 <= n <= 2*j-1
    return ((j-1)*n + (n-j)*(2*j-n) - 2 + 1)//2


def costs(p):
    return 112*p-22*comb(p, 2)


def lifts():
    assert max(130*n-22*gallai(12, n) for n in range(14, 22)) < -2
    assert min(gallai(11, n) for n in range(13, 22)) == 73
    assert 22*5 > 73
    assert min(costs(p) for p in range(2, 10)) > 174
    for psi in range(46, 65, 2):
        for k in range(23, 89):
            if (2*k+psi) % 22 == 0:
                assert (2*k+psi-132)//22 <= 4
        for drop in range(44, 133, 2):
            t = 1+(drop-44)//22
            assert 1 <= t <= 5 and psi+drop-22*t >= 68
            assert psi+2*drop-130 > 22*(2*t-2)
            if t-1 >= 6-4:
                assert 2*t-1 > 4
    assert 68+22 > 86 and 68+44 > 108
    cases = []
    for k in range(38, 50):
        for deficit in range(3):
            psi = 132-2*k+22*deficit
            if not 46 <= psi <= 78:
                continue
            if k < 49 and deficit > 0:
                continue  # the earlier one-split lemma
            if k == 49 and psi != 78:
                continue
            d = 2*deficit + 12
            assert 1000*k+3643 < 4643*d-4880*deficit
            assert k <= 43 or (k, psi) == (49, 78)
            cases.append((k, psi))
    assert 264-2*28-66 > 108
    assert 12+21 > 32
    print("First lifts requiring a descent", cases)
    for max_l, min_eta, cap in ((32, 50, 65), (38, 82, 55)):
        states = [(l, e) for l in range(12, max_l+1)
                  for e in range(min_eta, 87, 2) if (2*l+e) % 22 == 0]
        bound = max(6*l-23*((2*l+e)//22) for l, e in states)
        assert bound == cap < 73
        print("After independent lows, maximum edge budget", bound)
    assert [f for f in range(23, 28) if (2*f+86) % 22 == 0] == [23]
    assert max(132-2*49+22*z for z in range(5) if 132-2*49+22*z < 78) == 56


def forest(m, r=8):
    q, t = divmod(m-1, r-1)
    return q*comb(r, 2)+comb(t+1, 2)


def intersections():
    assert 42+134+130-216 > 22*4
    assert 264-2*23 > 216
    assert 216-42 == 174 and 24-21 >= 2
    for p in range(10, 22):
        ds = (174-2*p)//22
        assert 1000*p < 77763-9286*ds
    assert 111-22-1 == 88
    assert forest(10) == 31 and forest(11) == 34 and forest(10, 7) == 27
    assert forest(9) == 29 and forest(8, 7) == 22 and forest(7, 6) == 16
    disjoint = set()
    single = set()
    for D in (0, 1):
        phi = 42+22*D
        for i in range(2, 12):
            for delta in range(i+1):
                if phi+11*(42-2*D+delta)-9*i <= 416:
                    disjoint.add((i, delta))
                    assert (i, delta) in ((10, 0), (11, 0), (11, 1))
                    bound = forest(i) if delta == 0 else max(27+10, 31+4)-1
                    assert phi+112*i-22*bound > 416
        for i in range(2, 13):
            for s0 in range(50, 112):
                for s in range(s0, 113-i-s0):
                    # s0=|S'|, s=|S|, s+s0+i-1 <= 111
                    top = 186 if s == 50 else 208
                    tau0 = 186 if s0 == 50 else 208
                    tau = top-(top-(264-2*s)) % 22
                    limit = tau+tau0-130-phi
                    if costs(i) > limit:
                        continue
                    single.add(i)
                    if i == 2:
                        assert (limit-costs(i))//22 + D <= 1
                    elif i in (9, 10):
                        need = (112*i-limit+21)//22
                        assert need >= (35 if i == 9 else 40)
                        if i == 10:
                            assert max(31, 29+9-1, 22+16+1-2, 28+6+1-2,
                                       16+21+3-3, 21+21-3) < need
                    else:
                        assert i in (11, 12) and s0 == 50 and s <= 51
                        assert limit <= (220 if i == 11 else 200)-22*D
                        hmax = (limit+9*i-11*(21-D))//11
                        assert hmax <= (8 if i == 11 else 7)
                        for h in range(hmax+1):
                            assert 22*(8*(i-h)+(i-1)*h) < 2*(112*i+22*h-limit)
    print("Disjoint cases before low-forest bound", sorted(disjoint))
    print("One common site before structural tests", sorted(single))


def finish():
    assert 3703*21 == 77763
    assert 1000*50-9286*2 == 31428
    assert 4406-3703 == 703
    assert 31428+77763+2*940 == 111071
    remaining = []
    for D in (0, 1):
        for ds in range(100):
            for W in range(21-D, 30):
                least = 1000*max(50, 28+11*ds)-9286*ds+3703*W+4406*D
                if least <= 111000:
                    assert ds in (2, 3) and W == 21-D
                    assert W+D-12-ds <= 7 and least+2*940 > 111000
                    remaining.append((D, ds, W, least))
    print("Before two non-low crossings", remaining)


if __name__ == '__main__':
    rotations()
    lifts()
    intersections()
    finish()
