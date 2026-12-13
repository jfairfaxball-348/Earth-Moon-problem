"""Exact F_k census on S_11. NumPy supplies bounded-size integer lookup tables."""
import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import factorial
from pathlib import Path

import numpy as np

from partitions import nonedges, orbit_size, profile, required_mask, stable_partitions

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "validation" / "sulanke.json"
RESULT = HERE / "certificates" / "sulanke_census.json"


def alignment_masks(n, pairs, moon):
    """Every bijection occurs once, split by the image set of the first five labels."""
    cut = 5
    compatible = np.ones((n, n), dtype=np.uint32)
    for u, v in moon:
        compatible[u, v] = compatible[v, u] = 0
    masks = np.empty(factorial(n), dtype=np.uint32)
    offset = 0
    for chosen in combinations(range(n), cut):
        rest = sorted(set(range(n)) - set(chosen))
        left = np.array(list(permutations(chosen)), dtype=np.intp)
        right = np.array(list(permutations(rest)), dtype=np.intp)
        left_word = np.zeros(len(left), dtype=np.uint32)
        right_word = np.zeros(len(right), dtype=np.uint32)
        cross = np.zeros((cut, n, len(right)), dtype=np.uint32)
        for i, (u, v) in enumerate(pairs):
            if v < cut:
                left_word |= compatible[left[:, u], left[:, v]] << i
            elif u >= cut:
                right_word |= compatible[right[:, u-cut], right[:, v-cut]] << i
            else:
                cross[u] |= compatible[:, right[:, v-cut]] << i
        words = left_word[:, None] | right_word
        for u in range(cut):
            words |= cross[u, left[:, u]]
        masks[offset:offset + words.size] = words.ravel()
        offset += words.size
    assert offset == masks.size
    masks.sort()
    return masks


def packed_requirements(partitions, pairs):
    # A subset sum has at most 5832 entries. The three fields cannot carry.
    counts = Counter(map(len, partitions))
    assert sum(v for k, v in counts.items() if k <= 8) < 2**13
    assert counts[9] < 2**9 and counts[10] < 2**10 and counts[11] == 1
    required, weights = [], []
    for partition in partitions:
        k = len(partition)
        if k <= 10:
            required.append(required_mask(partition, pairs))
            weights.append(1 if k <= 8 else {9: 1 << 13, 10: 1 << 22}[k])
    return np.array(required, dtype=np.uint32), np.array(weights, dtype=np.uint32)


def histogram_by_palette(masks, required, weights, bits, disjoint_gaps):
    # Sort by high bits so a single low-bit subset table suffices at any time.
    low_bits = 17
    size = 1 << low_bits
    ends = np.searchsorted(masks, np.arange(1, (1 << (bits-low_bits)) + 1,
                                             dtype=np.uint32) << low_bits)
    totals = {k: np.zeros(len(required) + 2, dtype=np.int64) for k in range(8, 12)}
    disjoint = {k: np.zeros_like(row) for k, row in totals.items()}
    single_pair_square_sum = 0
    high = required >> low_bits
    low = required % size
    start = 0
    for group, stop in enumerate(ends):
        if stop == start:
            continue
        allowed = (high & group) == high
        table = np.zeros(size, dtype=np.uint32)
        np.add.at(table, low[allowed], weights[allowed])
        for bit in range(low_bits):
            stride = 1 << bit
            halves = table.reshape(-1, 2 * stride)
            halves[:, stride:] += halves[:, :stride]
        packed = table[masks[start:stop] % size]
        pairs = packed >> 22
        single_pair_square_sum += int((pairs * pairs).sum(dtype=np.uint64))
        disjoint_indices = np.flatnonzero(pairs == disjoint_gaps)
        values = packed % (1 << 13)
        for k in range(8, 12):
            if k == 9:
                values += (packed >> 13) % (1 << 9)
            elif k == 10:
                values += pairs
            elif k == 11:
                values += 1
            counts = np.bincount(values.astype(np.intp))
            totals[k][:len(counts)] += counts
            if disjoint_indices.size:
                counts = np.bincount(values[disjoint_indices].astype(np.intp))
                disjoint[k][:len(counts)] += counts
        start = stop
    assert start == len(masks)
    return totals, disjoint, single_pair_square_sum


def automorphism_count(n, edges):
    # Degree is an isomorphism invariant. Only permutations inside its classes matter.
    degrees = Counter(x for edge in edges for x in edge)
    classes = {}
    for x in range(n):
        classes.setdefault(degrees[x], []).append(x)
    groups = list(classes.values())
    total = 0
    for choices in product(*(permutations(group) for group in groups)):
        mapping = dict(zip(sum(groups, []), [v for group in choices for v in group]))
        if all(tuple(sorted((mapping[u], mapping[v]))) in edges for u, v in edges):
            total += 1
    return total


def check_sample(n, earth, moon, pairs, required, weights):
    # Compare the subset transform to direct partition enumeration on labelled unions.
    maps = [tuple(range(n)), tuple(reversed(range(n)))]
    maps.extend(tuple((a*u + b) % n for u in range(n)) for a in (2, 3, 5) for b in range(n))
    masks = []
    expected = {k: Counter() for k in range(8, 12)}
    for perm in maps:
        image = {tuple(sorted((perm[u], perm[v]))) for u, v in moon}
        masks.append(sum(1 << i for i, edge in enumerate(pairs) if edge not in image))
        counts = Counter(map(len, stable_partitions(n, earth | image)))
        for k in expected:
            expected[k][sum(count for blocks, count in counts.items() if blocks <= k)] += 1
    actual, _, _ = histogram_by_palette(np.array(sorted(masks), dtype=np.uint32), required,
                                        weights, len(pairs), len(pairs) - len(moon))
    for k, counts in expected.items():
        assert sum(actual[k]) == len(maps)
        assert all(actual[k][v] == count for v, count in counts.items())


def census():
    raw = json.loads(INPUT.read_text())
    n = raw["num_vertices"]
    earth, moon = (set(map(tuple, raw[key])) for key in ("edges_part1", "edges_part2"))
    pairs = nonedges(n, earth)
    assert n == 11 and len(pairs) == 29
    parts = list(stable_partitions(n, earth))
    profiles = [Counter(map(profile, ps)) for ps in (parts, stable_partitions(n, moon))]
    required, weights = packed_requirements(parts, pairs)
    check_sample(n, earth, moon, pairs, required, weights)
    masks = alignment_masks(n, pairs, moon)
    totals, disjoint, single_pair_square_sum = histogram_by_palette(
        masks, required, weights, len(pairs), len(pairs) - len(moon))
    aut = [automorphism_count(n, graph) for graph in (earth, moon)]
    assert aut == [1, 1]
    result = {"alignments": factorial(n), "layer_automorphism_orders": aut,
              "layer_partition_counts": [sum(h.values()) for h in profiles],
              "single_pair_second_moment": str(Fraction(single_pair_square_sum, factorial(n))),
              "edge_disjoint_alignments": int(disjoint[8].sum()), "k": {}}
    identity = Counter(map(len, stable_partitions(n, earth | moon)))
    for k in range(8, 13):
        hist = totals[min(k, 11)]
        counts = [(i, int(hist[i])) for i in np.flatnonzero(hist)]
        mass = int(hist.sum())
        first = sum(int(v) * cnt for v, cnt in counts)
        second = sum(int(v)**2 * cnt for v, cnt in counts)
        mean = sum(Fraction(a * profiles[1][shape], orbit_size(shape))
                   for shape, a in profiles[0].items() if len(shape) <= k)
        assert mass == factorial(n) and first == mean * mass
        result["k"][str(k)] = {
            "identity_F": sum(v for t, v in identity.items() if t <= k),
            "min_F": int(counts[0][0]), "max_F": int(counts[-1][0]),
            "missed": int(hist[0]), "sum_F": first, "sum_F_squared": second,
            "edge_disjoint_missed": int(disjoint[min(k, 11)][0]),
            "moment_upper_bound_on_missed": mass - (first**2 + second - 1) // second,
        }
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Replay requires ordinary Python assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate the census certificate")
    args = parser.parse_args()
    result = census()
    if args.write:
        RESULT.parent.mkdir(exist_ok=True)
        RESULT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    elif result != json.loads(RESULT.read_text()):
        raise SystemExit("Census certificate mismatch")
    print(json.dumps(result, indent=2))
