"""Direct Hall check for complementary palettes of sizes six and five."""
from itertools import combinations, combinations_with_replacement
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions")


def masks(points, size):
    return [sum(1 << x for x in subset) for subset in combinations(points, size)]


def run():
    missing = masks(range(11), 2)
    left = [a | b for a in masks(range(6), 2) for b in masks(range(6, 11), 2)]
    assert len(missing) == 55 and len(set(left)) == 150
    # For each missing set, a bit indicates which available four-sets
    # give a list of size two. For each colour, a bit indicates membership.
    eligible = {m: sum(1 << j for j, u in enumerate(left) if (u & ~m).bit_count() == 2)
                for m in missing}
    hit = [sum(1 << j for j, u in enumerate(left) if u & (1 << c)) for c in range(11)]
    bad_four = {m: 0 for m in [0] + masks(range(11), 1) + missing}
    for m in bad_four:
        for c in range(11):
            if m & (1 << c):
                bad_four[m] |= hit[c]
    total = worst = 0
    for ms in combinations_with_replacement(missing, 4):
        a, b, c, d = ms
        bad = bad_four[a & b & c & d]
        # Three residual lists fail Hall iff the union has size two.
        # The mask of missing colours common to these three then has size two.
        for x, y, z in combinations(ms, 3):
            m = x & y & z
            if m in eligible:
                bad |= eligible[m]
        count = bad.bit_count()
        if count > worst:
            worst, example = count, ms
        multiplicity = 24
        for m in set(ms):
            multiplicity //= factorial(ms.count(m))
        total += multiplicity
    assert total == 55**4
    assert worst <= 140
    print("Ordered quadruples covered", total)
    print("Possible unused four-sets", len(left))
    print("Most failures", worst, "fewest successes", len(left)-worst)
    print("One worst case", [[i for i in range(11) if m & (1 << i)] for m in example])
    # Check the worst case by trying all injections of the unused colours.
    from itertools import permutations
    assert worst == sum(not any(all(m & (1 << v) == 0 for m, v in zip(example, perm))
                               for perm in permutations(i for i in range(11) if u & (1 << i)))
                        for u in left)


if __name__ == "__main__":
    run()
