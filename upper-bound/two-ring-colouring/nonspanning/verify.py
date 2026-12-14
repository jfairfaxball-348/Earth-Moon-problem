"""Integer and local checks for Nonspanning identifications. Python 3.10+."""
from itertools import combinations, product
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def cut():
    assert min(11*p-2*comb(p, 2)+4*(p == 10) for p in range(2, 11)) >= 20
    assert 3*11-6-11//2 > 7
    assert 19+(19-12)//3 < 22
    assert 3+5 > 19-12 and 19-3*3 < 11
    assert min(j*(12-j) for j in range(2, 11)) == 20
    for w in range(5, 20):
        assert w-w//2 >= 3
    # Check pairwise endpoint counts and the star's savings on the
    # small triangulations also used by K. These are local controls only.
    root = Path(__file__).resolve().parents[1]
    lib = run_path(str(root/'critical-cuts'/'geometry.py'))
    reps = run_path(str(root/'twelve'/'first'/'verify.py'))['sphere_representatives']
    total = 0
    for n, triangulations in reps():
        for faces in triangulations:
            G = lib['graph'](n, lib['edges'](faces))
            for S in lib['masks'](set(range(n))):
                P = set(range(n))-S
                if not S or not P:
                    continue
                total += 1
                sides = [lib['components'](G, X) for X in (S, P)]
                crossing = sum(len(G[x] & P) for x in S)
                sites = sum(bool(G[x] & Y) for X, Y in ((S, P), (P, S)) for x in X)
                assert sites <= crossing+sum(len(A) == 1 for parts in sides for A in parts)
                for A, B in product(*sides):
                    w = sum(len(G[x] & B) for x in A)
                    if not w:
                        continue
                    contacts = sum(bool(G[y] & A) for y in B)
                    if min(len(A), len(B)) >= 2:
                        assert w-contacts >= min(3, len(A))
                    if len(A) <= 2 and len(B) >= 3:
                        x = max(A, key=lambda v: len(G[v] & B))
                        assert len(G[x] & B) >= 3
    assert total == 798
    print('Hall thresholds, star savings and endpoint controls on', total, 'small cuts checked.')


def small_sides():
    for p in range(2, 11):
        assert 22*(11*p-comb(p, 2)+2*(p == 10))-130*p > 158
    g = {}
    for c in (6, 7, 8):
        row = [0, 0]
        for l in range(2, 14):
            row.append(max(comb(b, 2)+row[l-b+1] for b in range(2, min(c, l)+1)))
        g[c] = row
    for p, delta in [(11, 158), (12, 158), (13, 136)]:
        m = (130*p+delta)//22
        dmax = 2*m-20-11*p
        need = 11*p-m
        caps = []
        for h in range(dmax+1):
            other = h*(p-h)+comb(h, 2)
            raw = g[8][p-h]+other
            caps.append(raw)
            if h <= 2:
                best = raw
            elif h == 3:
                assert dmax <= 4
                # Each degree is <= 13. A partial contact has size <= 3.
                best = max(g[7][p-h]+other, raw-3*5)
            else:
                assert h == dmax == 4 and p == 12
                best = max(raw-4*6, g[7][8]+other-min(5, comb(4, 2)), g[6][8]+other)
            assert best < need+h
        print('Omitted', p, 'maximum incident edges', m, 'excess cap', dmax,
              'need before excess', need, 'raw caps', caps)


def span_rows(kmax, lower, z):
    # Set B to its largest possible value. All slack is monotone in B.
    rows = []
    for k in range(12, kmax+1):
        for psi in range(lower, 87, 2):
            if (2*k+psi) % 22:
                continue
            d = (2*k+psi)//11
            D = d//2-6
            if D < 0:
                continue
            for Q in range(k-d+1):
                for r in range(int(Q > 0), min(Q, k-d-Q)+1):
                    inc = 12*r+Q
                    B = min(inc, (inc+2*D)//2)
                    C = 0 if psi >= 84 or Q == 0 else (6 if Q == 1 else 8)*D
                    E = 48*Q+12*r-6*B+(inc-B if r == 1 else 0)
                    slack = 25*z+10*D+C-E-(6*psi-18*d)
                    if slack >= 0:
                        rows.append((k, psi, d, D, Q, r, B, slack))
    return rows


def spanning():
    assert not span_rows(88, 84, 1)
    ordinary = span_rows(89, 80, 0)
    assert ordinary == [(81, 80, 22, 5, 1, 1, 11, 0)]
    assert 11 > 2*5 and comb(2, 2)+comb(8, 2) > 20
    exceptional = span_rows(89, 82, 1)
    assert exceptional == [(80, 82, 22, 5, 1, 1, 11, 13),
                           (80, 82, 22, 5, 2, 2, 18, 7),
                           (89, 86, 24, 6, 0, 0, 0, 1),
                           (89, 86, 24, 6, 1, 1, 12, 12)]
    for h, gaps in product(range(12), repeat=2):
        pieces = 4+gaps+h
        a, b = divmod(11-h, pieces)
        minimum = (pieces-b)*comb(a, 2)+b*comb(a+1, 2)
        assert minimum >= 10-5*h-5*gaps
    for k, psi, d, D, Q, r, B, slack in exceptional:
        if slack >= 10:
            assert Q == r == 1 and slack-7 < 10
            assert 2*(B-1) > 2*D and 13-B <= 2
            assert slack < 10+comb(8, 2)-20
    assert (2*77+86)//22 == 10 and 6*84-18*20 > 25+100+18
    print('Spanning candidates before strict gains, z = 0', ordinary)
    print('Spanning candidates before strict gains, z = 1', exceptional)


def rerouting():
    # Four missing edges use at most eight sites, up to relabelling.
    V = range(8)
    pairs = list(combinations(V, 2))
    tested = 0
    need = 0
    for count in range(5):
        for missing in combinations(pairs, count):
            tested += 1
            if any(all(x in e or y in e for e in missing) for x, y in pairs):
                continue
            need += 1
            found = False
            for (a, b), (c, d) in combinations(missing, 2):
                if len({a, b, c, d}) < 4:
                    continue
                found = True
                assert any(tuple(sorted((a, x))) not in missing
                           and tuple(sorted((b, y))) not in missing
                           for x, y in ((c, d), (d, c)))
            assert found
    print('Missing-edge patterns', tested, 'with cover number above two', need)


def marks():
    # Two faces abc and abd sharing an added edge ab. All four sites
    # are distinct. Overapproximate singly incident sites using only
    # the four original-edge flags local to these two faces.
    edges = [(0, 2), (1, 2), (0, 3), (1, 3)]
    examined = 0
    maxima = [0, 0, 0]
    for flags in product((0, 1), repeat=4):
        R = {i for i, flag in enumerate(flags) if flag}
        for mask in product((0, 1), repeat=4):
            old = [edge for edge, used in zip(edges, mask) if used]
            ends = [x if x in R else y for x, y in old if (x in R) != (y in R)]
            if any(x in ends and y in ends for x, y in old):
                continue
            examined += 1
            code = flags[0]+flags[1]
            # A mark on a triangle with a missing O--O edge is
            # always paid by the other (missing) crossing instead.
            charges = 0 if code == 0 else sum(ends.count(x) == 1 for x in R)
            maxima[code] = max(maxima[code], charges)
    assert maxima == [0, 2, 2]
    for D in range(5):
        for t in range(1, 6):
            assert t-1 < 6-D or (D >= 2 and t >= 3 and 2*t-1 > D)
            assert 2*(86+22*t)-64-130 == 22*(2*t-1)
            assert 108+22*(t-2) < 86+22*t and t-1 < 2+3
    print('Two incident faces, local patterns', examined, 'maximum marks by R ends', maxima)


def depths():
    for p in range(2, 10):
        assert 22*(11*p-comb(p, 2))-130*p > 154
    assert 22*(110-45+2)-1300 > 154
    assert 62+134 > 216-22 and 62+134+130-216 == 22*5
    for old in range(62, 87, 2):
        for new in range(old+4, 87, 2):
            if old+134-new <= 22*5:
                assert (old, new) == (62, 86)
    assert 108+22*comb(3, 2) < 192
    assert 62+112 > 216-44 and 192-80 > 5*22
    assert 208+130-22*7 < 192
    for n in (102, 103):
        phi = 264-2*n
        for p in range(13, n-12):
            for psi in range(62, 87, 2):
                k = n-p-1
                if (2*k+psi) % 22:
                    continue
                for a in range(2):
                    tau = psi+130-22*a
                    if tau < phi+134 or (tau-phi <= 136 and p < 14):
                        continue
                    D = (2*k+psi)//22-6
                    if D < a:
                        continue
                    if a:
                        assert k <= 88 and psi >= 84
                    else:
                        assert k <= 89
                        if psi == 64:
                            assert k <= 88 and D <= 4
                        if psi <= 78:
                            assert tau <= 208
                            if D <= 1:
                                assert k <= 46
                            else:
                                assert k+1 >= 50
    for j, kmax, lower in ((1, 46, 62), (2, 34, 66)):
        for k in range(12, kmax+1):
            for psi in range(lower, 87, 2):
                if (2*k+psi) % 22:
                    continue
                d = (2*k+psi)//11
                D = d//2+6*j-12
                if D < 0 or (j == 1 and D > 1):
                    continue
                z_cap = 0 if j == 1 else 1+int(psi == 86)
                assert 6*psi-18*d > 25*z_cap+24*D
                if j == 2 and k == 34:
                    assert psi == 86
    orders = []
    for k in range(12, 23):
        for psi in range(70, 87, 2):
            if (2*k+psi) % 22:
                continue
            b = k-12
            missing = comb(k, 2)-(130*k-psi)//22
            assert psi == 86-2*b and 0 <= b <= 8
            assert 2*missing == b*b+11*b-2
            assert (b == 0 and missing < 0) or missing > b*(b+1)
            orders.append(k)
    print('First and second depth budgets checked. Last orders before matching', orders)


def compare():
    for n in (102, 103):
        phi = 264-2*n
        T = phi+134
        assert 208-T < 18 and 208-(phi+112) < 44
        assert T > 192 or phi == 58
        seen = set()
        for p, pp in product(range(13, n-49), repeat=2):
            for i in range(1, min(p-1, pp)+1):
                j = n-p-pp+i
                if j < 0 or j >= 2:
                    continue
                b = phi+112*i-22*comb(i, 2)
                cap = (416-130*j-b)//22
                if j == 0:
                    assert i <= 3 and 5*i+cap <= 19
                elif i == 1:
                    assert cap+2 < 11
                elif i == 2:
                    assert cap <= 1 and min(p, pp)-i > 1
                else:
                    assert cap < 0
                seen.add((i, j, cap))
        print('Order', n, 'small intersections (i, j, cap)', sorted(seen))
    margins = []
    for a in range(6, 12):
        for i, j in ((2, 0), (1, 0), (0, 1)):
            m, b = a-i+1, 11-a-j
            if b < 0 or m >= 9 or (m == 8 and b):
                continue
            assert 13-m >= 2
            margins.append(22*(comb(m, 2)+m*b)-130*m)
    assert min(margins) == 14
    print('Minimum drop after protecting neighbours', min(margins))
    for n in (102, 103, 104):
        bound = 12*(n-28)-36*2
        assert (bound < 42*20) == (n < 104)
        print('Order', n, 'upper limit on 42W from the last inequality alone', bound)


if __name__ == '__main__':
    cut()
    small_sides()
    spanning()
    rerouting()
    marks()
    depths()
    compare()
    run_path(str(Path(__file__).resolve().parents[1]/'through-99'/'verify.py'))['rims']()
