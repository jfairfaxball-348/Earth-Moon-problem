"""Exact numerical checks for the cuts note. Python 3.10+."""
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")

HERE = Path(__file__).resolve().parent


def label_drops():
    def rho(i):
        return 130*i-22*comb(i, 2)
    assert rho(1)-86 == 44
    assert min(rho(i) for i in range(2, 11))-86 == 152
    assert min(rho(i) for i in range(3, 11))-108 > 150
    assert rho(11)-86 == 134 and rho(11)-108+22*6 > 150
    assert 150-44 < 112 and (150-44)//22 == 4
    assert 53*3+132 > 86+150 and rho(2) > 86+150
    print('Label drop, omission and collision thresholds checked.')


def depths():
    # Apply the old lift calculation at the new extrema. A low
    # exceptional vertex at depth one is allowed only at potential 86.
    for j, kmax, low in [(1, 88, 80), (2, 76, 84), (1, 44, 66), (2, 32, 70)]:
        cases = []
        for k in range(12, kmax+1):
            for phi in range(low, 87, 2):
                if (2*k+phi) % 22:
                    continue
                d = (2*k+phi)//11
                D = d//2+6*j-12
                if D < 0:
                    continue
                z = max(j-1, int(j == 1 and phi == 86))
                for q in range(k-d+1):
                    for r in range(int(q > 0), min(q, k-d-q)+1):
                        inc = 12*r+q
                        B = min(inc, (inc+2*D)//2)
                        C = 0 if phi >= 84 or not q else (6 if q == 1 else 8)*D
                        E = 48*q+12*r-6*B+(inc-B if r == 1 else 0)
                        slack = 12*k-48*d+25*z+10*D+C-E
                        if slack >= 0:
                            cases.append((k, phi, d, D, q, r, B, slack))
        expected = [(81, 80, 22, 5, 1, 1, 11, 0)] if (j, low) == (1, 80) else []
        assert cases == expected
        print('Depth', j, 'order <=', kmax, 'potential >=', low, 'before strict step', cases)
    for p in range(2, 11):
        assert 22*(11*p-comb(p, 2)+2*(p == 10))-130*p > 216-62
    assert (130*89-86) % 22 == 0
    assert (216-62+130*11)//22 == 72
    assert 2+1+6 < 11 and 4+6+6 < 2*10
    assert min(j*(12-j) for j in range(3, 10)) > 17+6
    assert 196 > 216-22 and 196+130-214 > 22*5
    assert 216-62-112 < 44 and 12*101 < 48*26-10-6
    for k in range(12, 22):
        for phi in range(74, 87, 2):
            if (2*k+phi) % 22 == 0:
                b = k-12
                missing = comb(k, 2)-(130*k-phi)//22
                if b == 6:
                    assert 2*missing == 100 > 5*17+12+2
                else:
                    assert (b == 0 and missing < 0) or (1 <= b <= 5 and 2*missing > 3*b*b)
    print('Ten and eleven omissions, the third descent and the deficit-one case checked.')


def overlaps():
    for p, pp in product(range(12, 52), repeat=2):
        for i in range(1, min(p, pp)+1):
            if i == 1 and pp <= p:
                continue
            j = 101-p-pp+i
            assert j >= 1
            if j == 1:
                assert i <= 2
                if i == 1:
                    assert (416-130-174)//22 + 2 < 11
                else:
                    assert (416-130-(62-260+22*21))//22 <= 1
    assert 208-4-174 < 44 and 208-196 < 18
    margins = []
    for a in range(6, 12):
        for i, j in ((2, 0), (1, 0), (0, 1)):
            m, b = a-i+1, 11-a-j
            if b < 0 or m >= 9 or (m == 8 and b):
                continue
            margins.append(22*(comb(m, 2)+m*b)-130*m)
    assert min(margins) == 14 > 208-196
    print('Small intersections and the protected-set comparison checked.')


def cuts():
    cases = {}
    for p in range(2, 52):
        for D in range(7):
            if not 196 <= 264-2*(101-p)+22*D <= 208:
                continue
            if p <= 10:
                assert 22*(11*p-comb(p, 2))-130*p > 208-62
                continue
            assert 12 <= p <= 73-11*D
            for W in range(12+D+3, (12*p+96*D)//42+1):
                F = W-12-D
                H = 12*p+96*D-42*W
                key = (D, W, F)
                cases[key] = max(H, cases.get(key, -1))
    assert cases == {(3, 18, 3): 12, (2, 19, 5): 6, (2, 18, 4): 48, (2, 17, 3): 90}
    for key in sorted(cases):
        print('D, W, F', key, 'maximum H', cases[key])
    # Compare six times the left side of the final inequality to 6H.
    assert 32*4 > 6*12
    assert 6*48+26*4 > 6*48
    assert 42*8-5*2 > 6*48
    assert min(7*13, 7*12+8, 7*12+comb(6, 2)) > 90
    for j in (1, 2):
        E = 48 if j == 1 else 63
        best = min(6*E+36*u-10*j+30*max(0, 12-u-3*j)
                   for u in range(max(4, 17-5*(j+1)), 18))
        assert best == (590 if j == 1 else 562) and best > 90*6
        print('Low triangular sites', j, 'minimum left side times six', best, '> 540')


def further_restrictions():
    weight = [0, 0, 0, 0, 17, 30, 43, 51]
    best = [0]
    for j in range(1, 13):
        best.append(max([0]+[b*weight[s]+best[j-(s-1+b)]
                             for b in (1, 2) for s in range(2, 8) if s-1+b <= j]))
    assert best == [0, 0, 0, 0, 17, 34, 60, 86, 102, 102, 102, 103, 120]
    charges = [min(s*weight[s]+t*weight[t]
                   for s, t in product(range(8), repeat=2) if s+t == 11-h)
               for h in range(5)]
    assert charges == [408, 300, 218, 136, 68]
    assert all(v >= 408-108*h for h, v in enumerate(charges))
    assert 528+120 == 108*6 and 528*2+120 > 108*7 and 528 > 108
    assert 105*120 < 528*24 <= 106*120
    print('New spanning charge budgets', best)
    print('Minimum charges for 0 to 4 high neighbours', charges)
    for n in (102, 103):
        assert 12*n < min(48*26-10, 48*26-10-8+15)
        assert 6*84-18*24 > max(60, 96-21*2, 60-73+7*12)
        phi = 264-2*n
        assert phi+112+22*3 > 216
        assert phi+26 in (84, 86)
        assert 2*(n-2)+phi+26 == 26*11
        assert 21*6+24*5-6*7 == 204
        assert 12*(n-2) < 48*26-70+204
    print('Checked deficit one and double loss at 102 and 103.')


if __name__ == '__main__':
    label_drops()
    run_path(str(HERE/'geometry.py'), run_name='__main__')
    earlier = run_path(str(HERE.parent/'through-99'/'verify.py'))
    earlier['rims']()
    earlier['pack']()
    depths()
    overlaps()
    cuts()
    further_restrictions()
