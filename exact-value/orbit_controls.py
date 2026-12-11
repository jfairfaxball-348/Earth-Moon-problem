"""Exact permutation and ordered-pair orbit calculations using only the stdlib."""
import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from pathlib import Path

from partitions import nonedges, orbit_size, profile, stable_partitions

HERE = Path(__file__).resolve().parent


def image_graph(edges, perm):
    return {tuple(sorted((perm[u], perm[v]))) for u, v in edges}


def partition_actions(n, group):
    universe = [tuple(sorted(p)) for p in stable_partitions(n, [])]
    ids = {p: i for i, p in enumerate(universe)}
    actions = []
    for perm in group:
        block_images = [sum(1 << perm[i] for i in range(n) if block >> i & 1)
                        for block in range(1 << n)]
        actions.append([ids[tuple(sorted(block_images[b] for b in p))] for p in universe])
    return ids, actions


def orbit_moments(left, right, actions, ids):
    sets = [{ids[tuple(sorted(p))] for p in side} for side in (left, right)]
    all_pairs = set(product(sets[0], repeat=2)) | set(product(sets[1], repeat=2))
    second = Fraction()
    while all_pairs:
        x, y = next(iter(all_pairs))
        orbit = {(a[x], a[y]) for a in actions}
        counts = [sum(u in side and v in side for u, v in orbit) for side in sets]
        second += Fraction(counts[0] * counts[1], len(orbit))
        all_pairs.difference_update(orbit)
    profiles = [Counter(map(profile, side)) for side in (left, right)]
    mean = sum(Fraction(count * profiles[1][p], orbit_size(p)) for p, count in profiles[0].items())
    return mean, second


def double_coset_sizes(earth, moon, group):
    left, right = ([p for p in group if image_graph(side, p) == side] for side in (earth, moon))
    pending = set(group)
    sizes = []
    while pending:
        rep = next(iter(pending))
        coset = {tuple(a[rep[i]] for i in b) for a in left for b in right}
        sizes.append(len(coset))
        pending.difference_update(coset)
    return sizes


def small_case(n, k, earth, moon):
    group = list(permutations(range(n)))
    ids, actions = partition_actions(n, group)
    left, right = ([p for p in stable_partitions(n, side) if len(p) <= k]
                   for side in (earth, moon))
    mean, second = orbit_moments(left, right, actions, ids)
    hist = Counter()
    for perm in group:
        union = earth | image_graph(moon, perm)
        hist[sum(len(p) <= k for p in stable_partitions(n, union))] += 1
    assert mean * len(group) == sum(v * c for v, c in hist.items())
    assert second * len(group) == sum(v*v*c for v, c in hist.items())
    sizes = double_coset_sizes(earth, moon, group)
    assert sum(sizes) == len(group)
    upper = int(len(group) * (1 - mean**2/second))
    return {"n": n, "k": k, "histogram": dict(sorted(hist.items())),
            "mean": str(mean), "second_moment": str(second),
            "double_coset_sizes": dict(sorted(Counter(sizes).items())),
            "moment_upper_bound_on_missed": upper, "certifies_full": upper < min(sizes)}


def one_pair_moment(n, graphs):
    # Partitions of type (2,1,...,1) correspond to single missing edges.
    all_edges = list(combinations(range(n), 2))
    def inventory(edges):
        return Counter(2-len(set(a) & set(b)) for a, b in product(edges, repeat=2))
    sizes = inventory(all_edges)
    left, right = (inventory(nonedges(n, side)) for side in graphs)
    return sum(Fraction(count * right[s], sizes[s]) for s, count in left.items())


def run():
    A = {(0, 1), (1, 2), (2, 3), (0, 3)}
    B = {(0, 1), (0, 2), (0, 3), (3, 4)}
    earths = [set(nonedges(5, side)) for side in (A, B)]
    assert len({tuple(sorted(Counter(map(profile, stable_partitions(5, side))).items()))
                for side in earths}) == 1
    matching = {(0, 1), (2, 3)}
    z = json.loads((HERE.parent / "validation" / "sulanke.json").read_text())
    graphs = [set(map(tuple, z[key])) for key in ("edges_part1", "edges_part2")]
    moment = str(one_pair_moment(11, graphs))
    census = json.loads((HERE / "certificates" / "sulanke_census.json").read_text())
    assert moment == census["single_pair_second_moment"]
    return {"cycle_complement": small_case(5, 4, earths[0], A),
            "tree_complement": small_case(5, 4, earths[1], A),
            "two_matchings": small_case(4, 2, matching, matching),
            "sulanke_single_pair_second_moment": moment}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Replay requires ordinary Python assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    path = HERE / "certificates" / "orbit_controls.json"
    encoded = json.dumps(run(), indent=2) + "\n"
    if parser.parse_args().write:
        path.write_text(encoded, encoding="utf-8")
    elif json.loads(encoded) != json.loads(path.read_text()):
        raise SystemExit("Orbit certificate mismatch")
    print(encoded, end="")
