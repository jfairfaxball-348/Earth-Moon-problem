"""Exact arithmetic and combinatorial checks for the proposed order-100 bound."""
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')


def interior():
    count = 0
    for phi in range(66, 87, 2):
        for tau in range(phi+44, phi+133, 2):
            t = 1 + (tau-phi-44)//22
            assert 1 <= t <= 5 and tau >= phi+22*t+22
            assert (2*tau-phi-130+21)//22 >= 2*t
            assert tau > max(86+22*t, 108+22*(t-1))
            count += 1
        assert phi+134 > 216-22
        assert phi+134+130-216 > 5*22
        assert 216-(phi+112) < 44
        for p in range(2, 11):
            assert 22*(11*p-comb(p, 2)+(p == 10))-130*p > 216-phi
    print('Extended interior bound, one-label parameter pairs', count)


def depth():
    # At depths 1 and 2 use the upper estimates for the deficit, the
    # number of exceptional lows and the correction from the earlier proof.
    for j, kmax, low in [(1, 87, 80), (2, 75, 84), (1, 42, 70), (2, 30, 74)]:
        cases = []
        for k in range(12, kmax+1):
            for phi in range(low, 87, 2):
                if (2*k+phi) % 22:
                    continue
                d = (2*k+phi)//11
                D = d//2 + 6*j - 12
                if D < 0:
                    continue
                for q in range(k-d+1):
                    for r in range(int(q>0), min(q, k-d-q)+1):
                        inc = 12*r+q
                        B = min(inc, (inc+2*D)//2)
                        C = 0 if phi >= 84 or not q else (6 if q == 1 else 8)*D
                        E = 48*q + 12*r - 6*B + (inc-B if r == 1 else 0)
                        rhs = 48*d-25*(j-1)-10*D-C+E
                        if 12*k >= rhs:
                            cases.append((k, phi, d, D, q, r, B, 12*k-rhs))
        expected = [(81, 80, 22, 5, 1, 1, 11, 0)] if (j, low) == (1, 80) else []
        assert cases == expected
        print('Depth', j, 'order <=', kmax, 'potential >=', low, 'before strict step', cases)
    assert comb(2, 2)+comb(8, 2) > 20
    for k in range(12, 23):
        for phi in range(78, 87, 2):
            if (2*k+phi) % 22:
                continue
            q = k-12
            missing = comb(k, 2) - (130*k-phi)//22
            assert (q == 0 and missing < 0) or (1 <= q <= 4 and missing > q*(2*q-1))


def pack():
    # At one M vertex the distinct cliques use disjoint sets of other
    # M vertices. A clique of size s has multiplicity a in {1,2}.
    options = [(s, a) for s in range(2, 8) for a in (1, 2)]
    best = [0]
    for budget in range(1, 13):
        best.append(max([0]+[a*(s-2)+best[budget-(s-1+a)]
                             for s, a in options if s-1+a <= budget]))
    assert best[12] == 12
    for h in range(12):
        for s in range(12-h):
            t = 11-h-s
            assert s*max(0, s-2)+t*max(0, t-2) >= 39-9*h
    print('Maximum charge at budgets 0 to 12', best)


def rims():
    # Vertex status in N(v) is M in P, R in P or in S. We deliberately
    # use no middle shortcut for vertices of S, even if their degree is 12.
    count = 0
    minima = []
    V = set(range(11))
    for k in range(5):
        smallest = 1000
        for split in (3, 4, 5):
            edges = [(i, 0 if i == split-1 else (split if i == 10 else i+1))
                     for i in range(11)]
            for exceptions in combinations(V, k):
                M = V-set(exceptions)
                for t in range(k+1):
                    for outside in combinations(exceptions, t):
                        S = set(outside)
                        adj = [set() for _ in V]
                        for a, b in edges:
                            adj[a].add(b)
                            adj[b].add(a)
                        while True:
                            new = []
                            for a, b in combinations(V, 2):
                                if b in adj[a] or (a in S and b in S):
                                    continue
                                mid = adj[a] & adj[b]
                                if mid & M or len(mid) >= 2:
                                    new.append((a, b))
                            if not new:
                                break
                            for a, b in new:
                                adj[a].add(b)
                                adj[b].add(a)
                        f = sum(b in adj[a] for a, b in combinations(M, 2))
                        changes = sum((a in S) != (b in S) for a, b in edges)
                        assert 6*f + 5*changes >= 6*(25-5*k)
                        smallest = min(smallest, 6*f+5*changes)
                        count += 1
        minima.append(smallest)
    assert count == 3*sum(comb(11, k)*2**k for k in range(5)) == 20529
    print('Two-ring placements', count, 'minimum 6f+5c by exception count', minima)


def intersections():
    # The root v belongs to P and P'. A potentially problematic nonedge
    # has at least one terminal in P and both outside P'.
    for n in range(95, 100):
        phi = 264-2*n
        T = phi+134
        assert 2*50-n+1 >= 2
        for tau in range(T, 209, 2):
            assert tau+130-22*6 < tau
            for other in range(T, 209, 2):
                assert other+130-22*7 < T
                assert 22*2 > tau+other-T-(phi+112)
                assert other-T < min(20, 2*20-22)
                assert tau+other-(other+4) < tau
    for a in range(6, 12):
        for inside, outside in ((2, 0), (1, 0), (0, 1)):
            if outside > 11-a:
                continue
            m = a-inside+1
            if m >= 9 or (m == 8 and 11-a-outside > 0):
                continue
            edges = comb(m, 2)+m*(11-a-outside)
            assert 22*edges-130*m > 8
    print('Checked overlap margins and protected-neighbour counts.')


def cuts():
    # The two deficits are D for S and F for P. Even if a side has an
    # isolated vertex, removing it leaves connected graphs in each layer.
    ranges = {}
    hard = set()
    for n in range(95, 100):
        for p in range(2, n-49):
            s = n-p
            for D in range(7):
                tau = 264-2*s+22*D
                if not 398-2*n <= tau <= 208:
                    continue
                if p <= 10:
                    assert 22*(11*p-comb(p, 2))-130*p > tau-(264-2*n)
                    continue
                assert p >= 12 and 2 <= D <= 5
                cap = (12*p+96*D)//42
                if cap < 12+D:
                    continue
                ranges.setdefault(D, set()).add(p)
                for W in range(12+D, cap+1):
                    F = W-12-D
                    assert W < 20 and F <= 4 and D <= 4
                    assert (D >= 3) + (F >= 3) <= 1
                    if 6+D+3*(F >= 3) >= 11 or 6+F+3*(D >= 3) >= 11:
                        hard.add((D, W, F))
    assert hard == {(3, 17, 2), (2, 17, 3), (2, 18, 4)}
    for D in sorted(ranges):
        print('S deficit', D, 'remaining P orders before boundary test', sorted(ranges[D]))
    for D, W, F in sorted(hard):
        slack = 12*(71-11*D) + 96*D - 42*W
        print('D, W, F', (D, W, F), 'maximum slack', slack)
        # Check 3 times the necessary inequality using only the local
        # lower bounds on U and Q proved for the exceptional drawings.
        for U in range(W+1):
            for Q in range(12):
                if D == 3 and U < 6:
                    continue
                if D == 2 and (U < 4 or (F == 4 and Q == 0 and U < 5)):
                    continue
                if F == 3:
                    if U >= 12:  # Deal separately with zero transitions.
                        assert 6*U > slack
                    if Q < 2 or (U == 4 and Q < 3):
                        continue
                E = 48 if Q == 2 else 21*Q
                assert 3*(E-min(U, 13*Q))+16*U > 3*slack
        assert 21*12 > slack
    assert min(j*(12-j) for j in range(2, 11)) == 20
    assert 264-2*100+22 == 86
    assert 48*26-10-6 > 12*100
    print('All three remaining boundary cases excluded by the stated inequalities.')


if __name__ == '__main__':
    interior()
    depth()
    pack()
    rims()
    intersections()
    cuts()
