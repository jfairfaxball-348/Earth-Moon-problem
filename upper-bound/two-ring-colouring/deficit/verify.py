"""Finite checks for the deficit and order-105 note. No solvers or local imports."""
from functools import lru_cache
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def partitions(n, length, least=0):
    if not length:
        if not n:
            yield ()
        return
    for x in range(least, n//length+1):
        for tail in partitions(n-x, length-1, x):
            yield (x,) + tail


def split(word):
    """Lengths of nonempty runs of M, allowing a single intact circle."""
    if all(x == 'M' for x in word):
        return (len(word),) if word else ()
    at = next(i for i, x in enumerate(word) if x != 'M')
    line = ''.join(word[at:] + word[:at]).replace('S', 'R')
    return tuple(sorted(len(p) for p in line.split('R') if p))


def capacity():
    # Twice the per-site charges, including the single extra point on a five-set.
    weights = ((0, 0, 0, 20, 33, 60, 87, 100),
               (0, 0, 0, 20, 33, 62, 87, 100),
               (0, 20, 28, 42, 60, 62, 87, 100))
    for w, limit in zip(weights, (12, 11, 10)):
        assert list(w) == sorted(w)
        best = [0]
        for j in range(1, limit+1):
            best.append(max(b*w[s]+best[j-s+1-b]
                            for s in range(1, 8) for b in (1, 2)
                            if b <= s and s-1+b <= j))
        print('Capacity', best)
        assert best[-1] <= 240
    short = set()
    total = 0
    for a in (0, 3, 4, 5):
        for word in product('MR', repeat=11):
            h = word.count('R')
            if h >= 4:
                continue
            rings = word[:a], word[a:]
            pieces = tuple(map(split, rings))
            if any(s >= 8 for p in pieces for s in p):
                continue
            total += 1
            score = sum(s*weights[min(ring.count('R'), 2)][s]
                        for ring, p in zip(rings, pieces) for s in p)
            if score + 216*h < 822:
                assert h == 2 and tuple(t.count('R') for t in rings) == (0, 2)
                assert score % 2 == 0 and score+2*(108+147) >= 822
                short.add((pieces, score//2))
    assert short == {(((4,), (2, 3)), 157), (((3,), (2, 4)), 178), (((3,), (3, 3)), 156)}
    print('Intact rotations', total, 'shortfalls before repairs', sorted(short))
    for h in range(4):
        options = [sum(s*weights[0][s] for s in p)
                   for p in partitions(11-h, 2+h) if max(p) <= 7]
        print('One gap, h', h, 'minimum, doubled', min(options))
        assert min(options)+216*h+354 >= 822
    assert 4*108 > 411 and 354+108 > 411 and 3*177 > 411
    assert min(sum(s*weights[0][s] for s in p)
               for p in partitions(11, 3) if max(p) <= 7) == 324
    for a, b in short:
        first, pair = a
        assert min(pair) >= 2
        assert first[0]*weights[0][first[0]]+sum(pair)*weights[2][sum(pair)] >= 2*195
    assert 531+120 >= 6*108 and 531*2+120 >= 7*147 and 531 >= 147
    assert 531*2-2*(177+147) == 414
    assert 24*531 == 12744 > 120*106


def forest(l, qs, j):
    """Gallai relaxation. Root a block tree in each component (Packing II)."""
    h = len(qs)

    def cap(b, new):
        def possible(k):
            r = 8-b
            if not r:
                return not k
            # Turan and a nonadjacent pair of complete contacts
            t, u = divmod(k, r)
            return ((r-u)*comb(t, 2)+u*comb(t+1, 2) <= j and
                    (k <= r or b <= 3+sum(qs[-2:])) and
                    (b-1)*(k-r) <= k+sum(qs))
        k = max(i for i in range(h+1) if possible(i))
        partial = [min(new, b-1, q+2) for q in qs]
        return sum(partial)+sum(new-t for t in partial[:k])

    blocks = [(b, comb(b, 2), cap(b, b), cap(b, b-1)) for b in range(2, min(l, 8)+1)]
    blocks += [(b, b, h*b, h*(b-1)) for b in range(5, l+1, 2)]

    @lru_cache(None)
    def extra(n):
        if not n:
            return 0
        return max(e+a+extra(n-b+1) for b, e, _, a in blocks if b-1 <= n)

    # Components can be traversed in any order.
    best = [0]
    for n in range(1, l+1):
        choices = [h+best[n-1]]
        for b, e, full, _ in blocks:
            for x in range(b, n+1):
                choices.append(e+full+extra(x-b)+best[n-x])
        best.append(max(choices))
    return best[-1]+comb(h, 2)-j


def omissions():
    for D, delta in [(0, 190), (1, 146)]:
        for p in range(2, 13):
            m = (130*p+delta)//22
            need = 11*p-m
            if p < 10:
                assert need > comb(p, 2)
                continue
            maximum = 2*m-(20-D)-11*p
            cap = max(forest(p-h, qs, j)-h-q
                      for h in range(maximum+1) for q in range(maximum-h+1)
                      for qs in partitions(q, h) for j in range(comb(h, 2)+1))
            print('Omission D, p, drop, need, cap', D, p, delta, need, cap)
            assert cap < need
        for p in (13, 14, 15):
            drop = 162-22*D
            m = (130*p+drop)//22
            assert 2*drop-134 == delta and drop-134 < 40
            for h in range(2*m-11*p-(20-D)+1):
                assert h <= 7 and 3*(p-h) > 2*m-11*p-h


def balance(m, k):
    a, b = divmod(m, k)
    return (k-b)*comb(a, 2)+b*comb(a+1, 2)


def span():
    # The estimates here are for a one-site split in the first quotient.
    for g, h in product(range(12), repeat=2):
        assert balance(11-h, 4+g+h) >= 10-5*h-5*g
        assert balance(11-h, 2+max(0,g-1)+max(0,h-int(g == 0))) >= 25-8*h-12*g
        if g >= 2 and h <= 2:
            assert balance(11-h, 1+g+h) >= 25-5*h-9*g+4
    candidates = []
    for k in range(23, 89):
        for psi in range(80, 87, 2):
            if (2*k+psi) % 22:
                continue
            d = (2*k+psi)//11
            D = d//2-6
            for Q in range(k-d+1):
                for r in range(int(Q>0), min(Q, k-d-Q)+1):
                    high = 12*r+Q
                    for B in range(min(high, (high+2*D)//2)+1):
                        E = 48*Q+12*r-6*B+max(0, high-B-2*comb(r, 2))
                        C = 0 if Q == 0 or psi >= 84 else (6 if Q == 1 else 8)*D
                        slack = 15+10*D+C-E-(6*psi-18*d)
                        if slack >= 0:
                            candidates.append((k, psi, Q, r, B, slack))
                            if Q == 1:
                                slots = 13-B
                                # g=0 gives one clique, g=1 at most two in this list
                                gain = min(comb(10-i, 2)+balance(i, 1+g)-(20-8*g)
                                           for i in range(slots+1) for g in (0, 1))
                                assert (B-1-D)*gain > slack
                            else:
                                assert (k, psi, Q, r, B, slack) == (81, 80, 2, 2, 18, 3)
    print('Large potential before local gains', candidates)
    assert 6*84-18*20 > 25+100+18
    assert min(balance(9, 3), balance(8, 3)) > 6
    # With four pieces and nine M sites, f=6 forces all pieces to have size >=2.
    assert all(min(p) >= 2 for p in partitions(9, 4) if sum(comb(s, 2) for s in p) <= 6)


def gallai(j, n):
    assert n >= j and n != j+1
    q = n-j
    if not q:
        return comb(j, 2)
    if n <= 2*j-2:
        return ((j-1)*n+q*(j-q)-2+1)//2
    return ((j-2)*(j+1)*n-j*(j-3)+2*j-3)//(2*j-2)


def small_orders():
    assert max(130*k-22*gallai(12, k) for k in range(14, 22)) < -2
    assert 130*22-22*gallai(12, 22) == 0
    assert max(130*k-22*gallai(12, k) for k in (14, 15)) < -2
    for k in (22, 23, 24):
        triple = min(gallai(11, k-b)+11*b-comb(b, 2)+3 for b in range(3, k-12))
        assert min(triple, k*(k-10)//2) > (130*k+2)//22
        assert triple == {22:139, 23:141, 24:142}[k]
    for k in (23, 24):
        m = (130*k-(132-2*k))//22
        lower = min(gallai(11, k-b)+11*b-comb(b, 2)+3 for b in range(3, k-12))
        print('Third quotient order, edges, independent-triple lower bound', k, m, lower)
        assert lower > m
        assert 2*m-11*k-3*(k-20) <= 2
    # Include the critical input at depth two even if either lift loses one edge.
    states = set()
    last = set()
    for k in range(23, 49):
        for phi in range(58, 79, 2):
            if (2*k+phi)%22:
                continue
            d = (2*k+phi)//11
            D = d//2-6
            if not 0 <= D <= 1:
                continue
            assert 6*phi-18*d > 25+33*D
            for new in range(phi+4, 87, 2):
                for l in range(23, k-10):
                    if (2*l+new)%22:
                        continue
                    d2 = (2*l+new)//11
                    z = 1+int(new >= phi+24)
                    assert 6*new-18*d2 > 25*z+max(5*d2, 12*d2-21)
                    assert l <= 37 and (new >= 66 or l <= 35)
                    states.add((l, new))
                    for f in range(23, l-10):
                        for psi in range(new+4, 87, 2):
                            if (2*f+psi)%22 == 0:
                                last.add((f, psi))
    print('Small lifts, depth two', sorted(states), 'depth three', sorted(last))
    assert last == {(23, 86), (24, 84)}


def comparison():
    for psi in range(58, 65, 2):
        for t in range(1, 6):
            sigma = psi+22*t+22
            assert 2*sigma-psi-130 > 22*(2*t-2)
            assert sigma-22*(t-1) >= 102 and sigma-22*(t-2) > 108
            assert t-1 < 6-4 or 2*t-1 > 4
        for k in range(23, 89):
            if (2*k+psi)%22 == 0:
                assert (2*k+psi)//22-6 <= 4
    for i in range(2, 7):
        floor = 54+112*i-22*comb(i, 2)
        if i <= 5:
            assert 54+440-9*i > 416
        assert (416-130-floor)//22 <= (1 if i == 2 else -1)
    for h in range(3):
        assert comb(7-h, 2) > 25-5*(2+h)
    for a in range(6, 12):
        for protected in (1, 2):
            m = a-protected+1
            if m <= 8 and (a, protected) != (9, 2):
                assert 22*(comb(m, 2)+m*(11-a)) > 130*m
    print('Pairing and intersection comparisons checked.')


def cycles():
    tested = 0
    for a in (3, 4, 5):
        for word in product('MRS', repeat=11):
            h = word.count('R')
            k = h+word.count('S')
            if k > 4:
                continue
            tested += 1
            rings = word[:a], word[a:]
            f = sum(comb(s, 2) for ring in rings for s in split(ring))
            c = sum((x == 'S') != (ring[i-1] == 'S')
                    for ring in rings for i, x in enumerate(ring))
            assert 2*f+3*c >= 50-10*k-6*h
            if not h and c and any(x == ring[i-1] == 'S'
                                   for ring in rings for i, x in enumerate(ring)):
                assert 2*f+3*c > 54-10*k
    assert tested == 20529
    assert 4*4 > 12*(105-28)-36*2-42*20
    assert 6*150-42*21 == 18
    assert 2*(comb(7, 2)-1)+3*2 > 54-10*2
    assert 3*13-6-9 > 13-1
    assert 264-2*27-66 > 108
    assert 132-2*37 == 58 and 154-2*48 == 58 and 198-2*59 > 78
    print('Shortcut and consecutive-crossing tests on', tested, 'placements passed.')


def twenty():
    # Walk lengths a,b use a+b edges and give savings of at least a.
    assert [i for i in range(1, 12) if i*(12-i) <= 20] == [1, 2, 10, 11]
    assert min(p*(12-p) for p in range(3, 10)) > 20 and 20+2*2 > 20
    # Charges for extra isolates, edges and large components.
    extras = [(i, e, a) for i, e, a in product(range(3), repeat=3)
              if 3*i+5*e+6*a <= 8]
    assert set(extras) == {(0, 0, 0), (1, 0, 0), (2, 0, 0),
                           (0, 1, 0), (1, 1, 0), (0, 0, 1)}
    for a, b, c, d in product(range(3, 12), repeat=4):
        free = 20-a-b-c-d
        if free < 0:
            continue
        assert (2*b+1 > 3+b) and (2*d+1 > 3+d)
        if free >= 6:  # two singleton contacts or one extra large pair
            assert a+c+2 <= 10
            assert a+c+3 >= 10 or a == c == 3
            assert a+c+3+2 >= 10
        for u in range(5, free+1):  # edge component
            assert a+b+c+2 >= 10
            assert a+c+(u+1)//2 >= 10 or a == 3
    print('Twenty crossing occurrences, possible extra components', sorted(extras))


def label_cases():
    def clique(i):
        return 130*i-22*comb(i, 2)
    assert min(clique(i)-128 for i in range(2, 11)) == 110 > 108
    assert clique(11)-128 == 92 > 86
    assert clique(1)-128 == 2
    # An ordinary end is always retained and a further ordinary omission is forced.
    before, after = set(), set()
    for D in range(7):
        for p in range(13, 76):
            if not 67 <= p+11*D <= 75:
                continue
            for i in (0, 1):
                for omitted in range(2, p):
                    k = p-omitted+i-1
                    if k < (38 if not i else 23):
                        continue
                    before.add(D)
                    if k < 38:
                        continue
                    after.add(D)
                    if D < 3:
                        assert p >= 45
                        if D == 2:
                            assert k <= 51 < 60
                        continue
                    assert 40 <= p <= 42 and 38 <= k <= 40
                    psi = 132-2*k
                    if not i:
                        assert omitted <= 3 and 11-5-omitted+1 > 3
                    else:
                        assert omitted <= 4
                        minimum = 112*omitted-22*comb(omitted, 2)
                        if minimum <= 2*p+22*D+psi:
                            assert omitted == 2 and minimum == 202
                            assert 2*p+22*D+psi < minimum+22
    assert max(before) == 4 and max(after) == 3
    print('Label cases, deficit ceilings before and after contraction', max(before), max(after))


if __name__ == '__main__':
    capacity()
    omissions()
    span()
    small_orders()
    comparison()
    cycles()
    twenty()
    label_cases()
