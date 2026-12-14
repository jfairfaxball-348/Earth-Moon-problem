"""Finite cross-checks for the Earth–Moon order note. Run with Python >=3.9."""
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb

if not __debug__:
    raise SystemExit('Run without -O to enable assertions.')


def rho(n, m):
    return 130*n - 22*m


def clique(n):
    return rho(n, comb(n, 2))


def arithmetic():
    k = 12
    ore = k * (k-3)
    other = max(2*k-6, k*k-5*k+2)
    assert (ore, other) == (108, 86)
    for n in range(3, 150):
        for d in range(0, 6*n-11):
            assert (rho(n, 6*n-12-d) <= other) == (n >= 89 + 11*d)
    # Drops in the label construction for each possible number of labels.
    base = [clique(i) - (other if i <= 2 else ore) for i in range(1, 12)]
    assert min(base) == 44
    assert base[1] == 152 and min(base[2:10]) == 202
    assert base[0] + 22*6 == 176
    assert base[-1] + 22 == clique(11) - other == 134
    for n in range(89, 96):
        g = rho(n, 6*n-12)
        assert (g + 134 > other + 130) == (n <= 90)
        assert g + 112 > other + 130 - 2*22
    # Even allowing infeasible values of r and B, no aggregate solution below 96.
    for n in range(89, 97):
        ok = []
        for q in range(n-23):
            ell = 24+q
            for r in range(min(q, n-ell)+1):
                for B in range((12*r+q)//2+1):
                    ub = 2*((6*n-12) - 11*ell) - (12*r + q - B)
                    if 25*ell - 7*B <= ub:
                        ok.append((q, r, B))
        assert ok == ([(0, 0, 0)] if n == 96 else [])
    print('Density, label drops, identification and aggregate counts passed.')


def rim_checks():
    # Construct the weakest closure of the two cycles under the two rules.
    cases = 0
    for a in (3, 4, 5):
        rims = [list(range(a)), list(range(a, 11))]
        edges = {tuple(sorted((c[i-1], c[i]))) for c in rims for i in range(len(c))}
        for flags in product(range(2), repeat=11):
            R = {i for i,x in enumerate(flags) if x}
            M = set(range(11)) - R
            e = set(edges)
            if len(R) <= 2:
                while True:
                    adj = [set() for _ in range(11)]
                    for i,j in e:
                        adj[i].add(j)
                        adj[j].add(i)
                    old = len(e)
                    for i,j in combinations(range(11),2):
                        common = adj[i] & adj[j]
                        if common & M or len(common) >= 2:
                            e.add((i,j))
                    if len(e) == old:
                        break
                assert all(set(combinations(c,2)) <= e for c in rims)
                if max(map(len,rims)) > 7:
                    continue  # K9 with the central vertex
            assert sum(i in M and j in M for i,j in e) >= 25-7*len(R)
            cases += 1
    print(f'Rim inequality passed for {cases} placements after clique exclusions.')


def order_checks():
    targets = []
    for n in range(91, 96):
        for s in range(3, n-1):
            p = n-s
            for d in range(6*s-11):
                edges = 6*s-12-d
                pot = rho(s, edges)
                if not rho(n,6*n-12)+134 <= pot <= 216:
                    continue
                assert pot > 216-22
                touching = (6*n-12)-edges
                if touching < 11*p-comb(p,2):
                    continue
                assert d <= 5 and 24 <= s-11*d <= n-67
                if n == 91:
                    assert pot == 216
                    targets.append((s,p,d,edges,touching))
    assert [row[0] for row in targets] == [24,35,46,57,68,79]
    # Case s=24.
    assert 23*12//2 > 132
    vals = [Fraction(108*(23-b)-88,20)+11*b-comb(b,2)+3 for b in range(3,11)]
    assert min(vals) == Fraction(669,5) > 132
    assert vals[0] == Fraction(683,5)
    # Case s=79. Check every numerical bound for Hall's test.
    assert targets[-1] == (79,12,5,457,77)
    for q in range(2,12):
        surplus = 11-q
        assert q-2+1+surplus < 11
        assert q+6+surplus < 2*10
        for k in range(3,10):
            assert (12-k)*k > 11+q
        assert q-2+surplus < 8*2
    assert targets[1:-1] == [(35,56,1,197,337),(46,45,2,262,272),
                             (57,34,3,327,207),(68,23,4,392,142)]
    print('Order-91 necessary rows after endpoint bounds (s, p, deficit, inside, touching):')
    for row in targets[1:-1]:
        print(row)


def ordered(it):
    return tuple(sorted(it))


def sphere_representatives():
    """Insert degree three or insert degree four into the union of adjacent faces.
    Through order 7, a min-degree vertex has degree <=4. On deleting one
    of degree 4 at least one diagonal is available to retriangulate.
    """
    reps = {tuple(combinations(range(4),3))}
    for n,expected in [(4,1),(5,1),(6,2),(7,5)]:
        if n > 4:
            candidates = set()
            for f in reps:
                for t in f:
                    new = {e+(n-1,) for e in combinations(t,2)}
                    candidates.add(ordered((set(f)-{t}) | new))
                for x,y in combinations(f,2):
                    if len(set(x) & set(y)) != 2:
                        continue
                    rim = set(combinations(x,2)) ^ set(combinations(y,2))
                    new = {e+(n-1,) for e in rim}
                    candidates.add(ordered((set(f)-{x,y}) | new))
            reps = set()
            while candidates:
                f = candidates.pop()
                reps.add(f)
                for perm in permutations(range(n)):
                    candidates.discard(ordered(ordered(perm[i] for i in t) for t in f))
        assert len(reps) == expected
        yield n, reps


def triangulation_checks():
    count = 0
    for n, reps in sphere_representatives():
        best = 10**5
        for f in reps:
            E = {e for t in f for e in combinations(t,2)}
            assert len(E) == 3*n-6 and len(f) == 2*n-4
            for code in product(range(3), repeat=n):
                # 0 is P, 1 is S minus A, 2 is A.
                if code.count(0) < 2:
                    continue
                if sum(bool(code[i] and code[j]) for i,j in E) < 2:
                    continue
                if any(code[i] == code[j] == 2 for i,j in E):
                    continue
                crossing = [(i,j) for e in E for i,j in (e, e[::-1])
                            if code[i] == 0 and code[j] != 0]
                loss = len(crossing) - len({i for i,j in crossing if code[j] == 2})
                mixed = sum(sum(code[i] == 0 for i in t) == 1 for t in f)
                assert loss >= 3 and mixed >= 3
                best = min(best, loss)
                count += 1
        print(f'Order {n}: {len(reps)} sphere types, minimum loss '
              + (str(best) if best < 10**5 else 'not applicable'))
    print(f'Triangulation fact passed on {count} eligible assignments.')


if __name__ == '__main__':
    arithmetic()
    rim_checks()
    order_checks()
    triangulation_checks()
