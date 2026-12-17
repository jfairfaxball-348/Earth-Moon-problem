"""Enumerate colour subsets as bit masks and audit the two small-cut corollaries."""
from fractions import Fraction
from collections import Counter
from itertools import combinations_with_replacement, product


def mask_rate(q, a, b, d):
    # Colours absent on side A are the bottom a bits. Count possible lists
    # from side B and group by actual number of choices left at the vertex.
    sizes = Counter((mask >> a).bit_count()
                    for mask in range(1 << q) if mask.bit_count() == q - b)
    return sum(Fraction(q * n, (k + 1) * sum(sizes.values()))
               for k, n in sizes.items() if k <= d)


def table(q):
    rates = {}
    for a, b, d in product(range(q + 1), repeat=3):
        degree = a + b + d
        if degree >= q and max(b+d, a+d) <= q - 2:
            rate = mask_rate(q, a, b, d)
            assert rate < degree - q + 1
            rates[a, b, d] = rate
    return rates


def check_small(rates, s):
    # m = number left in the separator. Each vertex already moved could
    # have added at most two crossing edges. The remaining degree is 11 or 12.
    for m in range(1, s + 1):
        cap = 2 * (s - m)
        options = sorted((a, b, d, rate) for (a, b, d), rate in rates.items()
                         if a <= b and d < m and a+b+d <= 12)
        best = max(t[3] for t in options)
        if cap + m * best < 11:
            print(f's={s} m={m}: upper bound {cap + m * best} < 11')
            continue
        assert m <= 3 and s == 7
        possible = 0
        max_cut = 0
        extreme = set()
        for profile in combinations_with_replacement(options, m):
            # If a record has the smaller outside degree on the other side,
            # the orientation bound below is unaffected.
            total = sum(row[3] for row in profile)
            if cap + total < 11:
                continue
            internal = sum(row[2] for row in profile)
            if internal % 2:
                continue
            possible += 1
            # Assign each remaining vertex to minimise the cost of its
            # outside edges. Among m vertices a cut has at most floor(m²/4)
            # edges and of course no more than their total edge count.
            extra = min(m*m // 4, internal // 2)
            cut = cap + sum(row[0] for row in profile) + extra
            max_cut = max(cut, max_cut)
            assert cut <= 19
            if cut == 19:
                extreme.add(tuple(t[:3] for t in profile))
        print(f's={s} m={m}: {possible} profiles, cut at most {max_cut}')
        if m == 1:
            assert not extreme
        if m == 2:
            assert extreme == {((3, 8, 1), (5, 6, 1)), ((4, 7, 1),)*2}
        if m == 3:
            assert extreme == {((3, 7, 2),)*3}
        for t in sorted(extreme):
            print('  check both orientations for', t)


if __name__ == '__main__':
    for q in range(4, 13):
        rates = table(q)
        print('q', q, 'profiles', len(rates), 'smallest margin',
              min(a+b+d-q+1-rate for (a, b, d), rate in rates.items()))
    check_small(table(11), 6)
    check_small(table(11), 7)
