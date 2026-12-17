"""Controls for the diamond and an independent count with no proof-file imports."""

from itertools import combinations, combinations_with_replacement, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def diamond():
    # Put the two colours of a first. At most eight labels occur on four pairs.
    a = (0, 1)
    lists = tuple(combinations(range(8), 2))
    tested = failed = 0
    for b, u, v in product(lists, repeat=3):
        tested += 1
        for x, y in product(a, b):
            if x != y and set(u) != {x, y} and set(v) != {x, y}:
                break
        else:
            assert a == b
            failed += 1
    print("Diamond list assignments after fixing one pair", tested, "blocked", failed)


def weight(s, outside):
    if outside >= 2:
        return (0, 0, 140, 250, 304, 326, 337, 348, 423)[s]
    return (0, 0, 0, 89, 303, 326, 337, 348, 423)[s]


def direct_slots():
    # For two occurrences sharing slots, allow every possible common size,
    # including partial overlap. Do not replace both by the larger clique.
    for t in range(3):
        peak = count = 0
        for k in range(13-t):
            for sizes in combinations_with_replacement(range(1, 9), k):
                n = sum(sizes)
                sharing = (0,) if k < 2 else range(sizes[-2])
                for reused in sharing:
                    if n-reused <= 12-t:
                        count += 1
                        peak = max(peak, sum(weight(s, t) for s in sizes))
        assert peak <= 1000
        print("Slot patterns", t, count, "peak", peak)


def rotations():
    # Disjoint cycles represented by successor arcs. Remove arcs at gaps,
    # remove high sites, compute components, then count their flanking sites.
    totals = [0, 0, 0]
    minimal = [100000]*3
    sites = set(range(11))
    for a in (0, 3, 4, 5):
        arcs = [(x, x+1 if x+1 < hi else lo) for lo, hi in ((0, a), (a, 11))
                for x in range(lo, hi)]
        for high_count in range(4):
            for hi in combinations(range(11), high_count):
                for missing in range(3):
                    for cut in combinations(arcs, missing):
                        nbr = [set() for _ in range(11)]
                        for x, y in arcs:
                            if (x, y) not in cut:
                                nbr[x].add(y)
                                nbr[y].add(x)
                        unseen = sites.difference(hi)
                        value = high_count * 940
                        while unseen:
                            todo = [unseen.pop()]
                            adjacent = set()
                            for x in todo:
                                for y in nbr[x]:
                                    if y in unseen:
                                        unseen.remove(y)
                                        todo.append(y)
                                    elif y in hi:
                                        adjacent.add(y)
                            if len(todo) >= 9:
                                break
                            value += len(todo)*weight(len(todo), len(adjacent))
                        else:
                            assert value+1500*missing >= 3643
                            totals[missing] += 1
                            minimal[missing] = min(minimal[missing], value)
    print("Rotations with 0, 1, 2 gaps", totals, "minima with actual flanks", minimal)


def small_lifts():
    # Edge enumeration instead of generating integral potentials.
    candidates = []
    for k in range(38, 50):
        for m in range((11*k+1)//2, 6*k-5):
            rho = 130*k-22*m
            if rho < 46 or rho > 78:
                continue
            if k == 49 and rho != 78:
                continue
            if k < 49 and m != 6*k-6:
                continue
            for l in range(12, k-10):
                for f in range((11*l+1)//2, 6*l+1):
                    psi = 130*l-22*f
                    if not rho+4 <= psi <= 86:
                        continue
                    lows = 12*l-2*f
                    assert f-11*lows < 73
                    for i in range(23, l-10):
                        for edges in range((11*i+1)//2, 6*i+1):
                            if psi+4 <= 130*i-22*edges <= 86:
                                candidates.append((k, m, l, f, i, edges))
                                assert (i, edges) == (23, 132)
    print("Third choices before the three-exception argument", sorted(set(candidates)))


def final_sum():
    # Work with both actual induced deficits. The upper bound on the
    # crossing count follows from the direct count, but no cutoff on W is needed.
    before = set()
    for n in range(89, 112):
        for d in range(min(1, (n-89)//11)+1):
            for s in range(50, n-21):
                p = n-s
                for ds in range(6*s-11):
                    if 264-2*s+22*ds > 208:
                        break
                    for dp in range(6*p-11):
                        w = 12+ds+dp-d
                        if w+d < 21:
                            continue
                        # L-Q = 12p - (2e(P)+W)
                        difference = 12*p-2*(6*p-12-dp)-w
                        rhs = (1000*p+940*w+4880*d) - 4643*difference
                        if rhs < 0:
                            continue
                        before.add((d, ds, dp))
                        assert 3*p-6-dp > p-1 and rhs < 2*940
    print("Feasible deficit triples before the crossing correction", sorted(before))


if __name__ == '__main__':
    diamond()
    direct_slots()
    rotations()
    small_lifts()
    final_sum()
