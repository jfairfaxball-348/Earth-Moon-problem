"""Integer checks for the three extra orders. Standard Python, no input."""
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def edge_min(k, n):
    if n == k:
        return comb(n, 2)
    assert n >= k + 2
    if n <= 2*k-2:
        return ((k-1)*n+(n-k)*(2*k-n)-2+1)//2
    return ((k-2)*(k+1)*n-k*(k-3)+2*k-3)//(2*k-2)


def small_lifts():
    assert 52073 > 1000*46 and 60885 > 1000*50
    assert min(112*p-22*comb(p, 2) for p in range(2, 10)) > 216-40
    assert 264-2*29-66 > 108
    assert 130*14-22*edge_min(12,14) < 66
    for drop in range(44, 133, 2):
        t = 1 + (drop-44)//22
        assert 1 <= t <= 5 and 44+drop-22*t >= 66
        assert 44+2*drop-130 > 22*(2*t-2)
    assert all(130*n-22*edge_min(12, n) <= 0 for n in range(14, 23))
    assert edge_min(11, 13) == 73 and min(edge_min(11, n) for n in range(14, 40)) > 77
    third = set()
    exceptional = set()
    for k, psi in [(44, 44), (45, 42), (46,40), (50, 76)]:
        for ell, eta in product(range(23, k-10), range(psi+4, 87, 2)):
            if (2*ell+eta) % 22:
                continue
            if eta < 66:
                assert ell <= 35 and eta >= 44
                assert ell-21 <= 14 and ell-12+1 <= 24
            d = (2*ell+eta)//11
            left = 6*ell - 23*d//2
            if left >= 73:
                exceptional.add((ell, eta, d, left))
                assert (ell, eta, d, left) in [(32, 46, 10, 77), (33, 44, 10, 83)]
                assert 6*ell-11*d//2-11*(d+1) < 73
                for z in range(13, ell-d+1):
                    if edge_min(11,z) + ell-d-z <= left:
                        assert z == 13 and ell == 33 and left == 83
                        assert 73 + ell-d-z == left
                        assert 8*8 > 4*16-8
            for f, theta in product(range(23, ell-10), range(eta+4, 87, 2)):
                if (2*f+theta) % 22 == 0:
                    third.add((f, theta))
    print("Residual budget at least 73", sorted(exceptional))
    print("Last critical orders and potentials", sorted(third))
    assert third == {(23, 86), (24, 84)}


def first_cut():
    assert min(112*p-22*comb(p, 2) for p in range(2, 10)) > 216-36
    for a, j in product(range(6, 12), (1, 2)):
        m = a+1-j
        if m <= 8:
            assert (22*(comb(m, 2)+m*min(4, 11-a)) <= 130*m) == ((a, j) == (9, 2))
    # k <= 91 in the exceptional first comparison since |A|>=22 and |I|>=2.
    assert (2*91+64-132)//22 == 5
    assert (2*88+42-132)//22 == 3
    for k in range(23, 92):
        for psi in range(40, 65, 2):
            if (2*k+psi) % 22 == 0:
                assert (2*k+psi-132)//22 <= 5
    close = []
    for n, p, D, ds in product((112, 113, 114), range(10, 25), range(3), range(9)):
        if p + 11*ds > n-24:
            continue
        for W in range(21-D, 12*p+1):
            rhs = 3703*W-9286*ds+4406*D
            if 1000*p >= rhs:
                dp = W+D-12-ds
                assert 3*p-6-dp >= p and 0 <= dp <= 7
                assert 1000*p < rhs+940*(4-D)
                close.append((n, p, D, ds, W))
    print("First count before non-low crossings", close)


def cap(s, maximum):
    return 264 - 2*s + 22*((maximum-264+2*s)//22)


def bounds():
    # Output upper bounds on Delta_I+22e(A,C), adjusted by +22D.
    rows = {}
    for n in (112, 113, 114):
        for j in (0, 1):
            for i in range(2, n+j-99):
                for b in range(50, (n+j-i)//2+1):
                    a = n+j-i-b
                    u = cap(a, 186 if a <= 51 else 208)
                    v = cap(b, 186 if b <= 51 else 208)
                    bound = u+v-130*j-(264-2*n)
                    if not j:
                        max_delta = (bound+9*i-462)//11
                        if max_delta >= 0:
                            assert max_delta == 0
                            blocks, extra = divmod(i-1, 7)
                            assert 112*i-22*(28*blocks+comb(extra+1, 2)) > bound
                    else:
                        if i == 2 and bound >= 246:
                            assert (n, a, b, v) == (114, 61, 52, 204)
                            for g in range(2, 6):
                                assert 10*(2+g*(10-g)) <= 4*comb(10, g)
                                assert 10*g <= 2*comb(10, g-1)
                        rows[i] = max(rows.get(i, 0), bound)
                        if i >= 11:
                            assert a-b <= 4
    for i, bound in sorted(rows.items()):
        if i == 2:
            assert bound <= 246
        elif i <= 8:
            assert bound < 112*i-22*comb(i, 2)
        elif i <= 10:
            assert (112*i-bound+21)//22 >= {9: 35, 10: 40}[i]
        else:
            assert bound <= 242
            assert (bound+9*i-231)//11 <= {11: 10, 12: 9, 13: 10, 14: 9, 15: 10}[i]
            assert (112*i-bound+21)//22 >= {11: 45, 12: 51, 13: 56, 14: 62, 15: 67}[i]
    print("One common vertex", sorted(rows.items()))
    assert max(rows[i] for i in range(11, 16)) <= 242


def interior():
    # h is the non-low count, delta total degree above 11 on I, z=e(I-L).
    for i, target, upper in [(11, 45, 10), (12, 51, 9), (13, 56, 10), (14, 62, 9), (15, 67, 10)]:
        checked = 0
        best = 0
        for h in range(upper+1):
            low = i-h
            for delta in range(h, (upper if h else 0)+1):
                for r in range(7, max(7, h)+1):
                    # r=7 includes every case with maximum r_v <=7.
                    lost = max(0, h-8)
                    if r == 8:
                        lost = 7-(delta-h)
                    if r == 9:
                        lost = 14 if delta == h else 12
                    if r == 10:
                        lost = 21
                    for z in range(comb(h, 2)-lost+1):
                        for b in range(3 if r == 7 and h >= 7 else 1):
                            # b incidences of type (7 high, 1 low)
                            for a in range(low-b-int(b > 0)+1):
                                # a incidences of type (7 high, 0 low)
                                if a and (r != 7 or h < 7):
                                    continue
                                if r == 7:
                                    if h == delta and comb(h, 2)-z <= 3 and a+b >= 3:
                                        continue
                                    total = 15*b+14*a+(low-a-b)*min(13, h+7)
                                    if b:
                                        total -= 12-delta
                                    deg_cap = 8*low-a
                                else:
                                    total = 2*r*low
                                    if r == 8 and comb(h, 2)-z <= (9 if h == 8 else 8):
                                        total = min(total, 32+14*(low-2))
                                    if r == 9 and h == 9 and z >= 20:
                                        total = min(total, 36+16*(low-2))
                                    deg_cap = r*low
                                # high-high, low-high and low-low edges
                                if 2*z+7*(a+b) > 11*h+delta:
                                    continue
                                best = max(best, min(z+total//2, (deg_cap+11*h+delta)//2)-delta)
                                checked += 1
        print("Intersection", i, "profiles", checked, "upper", best, "required", target)
        assert best < target


def finish():
    close = []
    for n, D, s in product((112, 113, 114), range(2), range(50, 89)):
        p = n-s
        if p < 25:
            continue
        for ds, W in product(range(10), range(21-D, 12*p+1)):
            if 264-2*s+22*ds > 208:
                continue
            rhs = 797832*W-1997408*ds+929712*D
            if 206528*p >= rhs:
                dp = W+D-12-ds
                assert 0 <= dp <= 7 and 3*p-6-dp >= p
                assert 206528*p < rhs+200872*2*(2-D)
                close.append((n, D, s, ds, W))
    print("Second count before non-low crossings", close)


if __name__ == '__main__':
    small_lifts()
    first_cut()
    bounds()
    interior()
    finish()
