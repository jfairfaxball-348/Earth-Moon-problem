"""Numerical checks for the order-100 addendum. Run with Python 3.10+."""
from itertools import combinations_with_replacement
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')


def pairing():
    # Minimal number of edges is not needed for the greedy argument,
    # except that a prescribed first pair must exist.
    for t in range(1, 6):
        tau = 86+22*t
        assert 22*(2*t-1) == 2*tau-64-130
        for remaining in range(1, t+1):
            assert 2*t-1-2*(t-remaining) == 2*remaining-1 >= 1
        assert 66-5 > 6*12-12
        assert 2*3 > t
    for k in range(12, 99):
        if (2*k+86) % 22:
            continue
        d = (2*k+86)//11
        deficit = d//2-11
        if deficit >= 0:
            assert (k, deficit) in [(78, 0), (89, 1)]
            assert 48*d-12*k > 50+16*deficit+6
    print('All pairing thresholds and the single extra edge checked.')


def depths():
    # Replay the depth inequality with the new ranges, using the
    # exact same bounds on C and the one-vertex correction.
    for j, kmax, low in [(1, 88, 80), (2, 76, 84), (1, 43, 68), (2, 31, 72)]:
        cases = []
        for k in range(12, kmax+1):
            for phi in range(low, 87, 2):
                if (2*k+phi) % 22:
                    continue
                d = (2*k+phi)//11
                D = d//2+6*j-12
                if D < 0:
                    continue
                for q in range(k-d+1):
                    for r in range(int(q>0), min(q, k-d-q)+1):
                        inc = 12*r+q
                        B = min(inc, (inc+2*D)//2)
                        C = 0 if phi >= 84 or not q else (6 if q == 1 else 8)*D
                        E = 48*q+12*r-6*B+(inc-B if r == 1 else 0)
                        slack = 12*k-48*d+25*(j-1)+10*D+C-E
                        if slack >= 0:
                            cases.append((k, phi, d, D, q, r, B, slack))
        expected = [(81, 80, 22, 5, 1, 1, 11, 0)] if (j, low) == (1, 80) else []
        assert cases == expected
        print('Depth', j, 'order <=', kmax, 'potential >=', low, 'before strict step', cases)
    for k in range(12, 21):
        for phi in range(76, 87, 2):
            if (2*k+phi) % 22 == 0:
                b = k-12
                missing = comb(k, 2)-(130*k-phi)//22
                assert (b == 0 and missing < 0) or (
                    1 <= b <= 5 and 2*missing > 3*b*b)
    for p in range(2, 11):
        assert 22*(11*p-comb(p, 2)+2*(p == 10))-130*p > 216-64
    assert 198 > 216-22 and 198+130-216 > 22*5
    assert 216-64-112 < 44
    print('Third descent orders and the initial descent margins checked.')


def intersections():
    for p in range(12, 51):
        for pp in range(12, 51):
            # With only the root in common the other side must see
            # exactly six neighbours outside and shrinks by one on adding v.
            if pp <= p:
                continue
            assert 100-p-pp+1 >= 2 and p-2 >= 2
            assert 208-4-176 < 2*22
    assert 208-198 < 18
    margins = []
    for a in range(6, 12):
        for i, j in ((2, 0), (1, 0), (0, 1)):
            m, b = a-i+1, 11-a-j
            if b < 0 or m >= 9 or (m == 8 and b):
                continue
            margins.append(22*(comb(m, 2)+m*b)-130*m)
    assert min(margins) == 14 > 208-198
    print('Intersection and protected-set margins checked.')


def boundary():
    exceptional = {}
    for p in range(2, 51):
        for D in range(7):
            if not 198 <= 264-2*(100-p)+22*D <= 208:
                continue
            if p <= 10:
                assert 22*(11*p-comb(p, 2))-130*p > 208-64
                continue
            assert 12 <= p <= 72-11*D
            for W in range(12+D, (12*p+96*D)//42+1):
                F = W-12-D
                H = 12*p+96*D-42*W
                assert W < 20 and max(D, F) <= 4
                if max(6+D+3*(F >= 3), 6+F+3*(D >= 3)) >= 11:
                    key = (D, W, F)
                    exceptional[key] = max(H, exceptional.get(key, -1))
    assert exceptional == {(3, 18, 3): 0, (3, 17, 2): 42,
                           (2, 18, 4): 36, (2, 17, 3): 78}
    assert 3*42 < 3*21 + 13*6
    assert 3*36 < 3*21 + 13*4
    assert 3*36 < 16*8
    assert 3*78 < min(3*48+13*7, 3*63+13*4, 3*7*12)
    for t in range(6):
        f = min(comb(s, 2)+comb(11-t-s, 2) for s in range(12-t))
        assert f >= 25-5*t+int(t >= 2)
    for walks in combinations_with_replacement(range(3, 6), 3):
        if sum(walks) == 11:
            assert sum(s//2 for s in walks) <= 5
    for case in sorted(exceptional):
        print('D,W,F', case, 'maximum H', exceptional[case])
    print('All four boundary comparisons passed.')


if __name__ == '__main__':
    prior = run_path(str(Path(__file__).resolve().parents[1]/'through-99'/'verify.py'))
    prior['rims']()
    prior['pack']()
    pairing()
    depths()
    intersections()
    boundary()
