"""Replay the overlap audit and the order-38 page-permutation pilot."""

import argparse
import collections
import gzip
import itertools
import json
import runpy
from pathlib import Path

from check_alignment import verify
from page_alignment import read_pages, search, validate_pages

RESEARCH = Path(__file__).resolve().parents[1]
B = RESEARCH / "ai-agent-b"
GROUP = [8, 19, 20, 21, 22, 23, 24, 25]


def archive(path):
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        return json.load(stream)


def replay_overlaps():
    source = B / "2026-12-06-page-bank"
    data = archive(source / "evidence.json.gz")
    bijections = runpy.run_path(str(source / "verify.py"))["induced_bijections"]
    donors = collections.defaultdict(list)
    for row in data["bases"]:
        n, first, second = read_pages(row)
        validate_pages(n, first, second)
        donors[n, tuple(sorted(row["core"]))].append((first, second))
    known = {(row["n"], frozenset(map(tuple, row["edges"]))): row["c"] for row in data["proper9"]}
    overlap_unions, disjoint_unions = set(), set()
    counts = collections.Counter()
    for (n, core), pairs in donors.items():
        clique = set(itertools.combinations(core, 2))
        for left, right in itertools.product(pairs, repeat=2):
            for first, second in itertools.product(left, right):
                for perm in bijections(core, tuple(sorted(second & clique)), tuple(sorted(clique-first))):
                    moved = {tuple(sorted((perm.get(u, u), perm.get(v, v)))) for u, v in second}
                    overlap = bool(first & moved)
                    counts[overlap] += 1
                    key = (n, frozenset(first | moved))
                    if key not in known:
                        raise ValueError("an alignment is missing its archived colouring")
                    (overlap_unions if overlap else disjoint_unions).add(key)
    for (n, edges), palette in known.items():
        if (len(palette) != n or any(type(c) is not int or not 0 <= c < 9 for c in palette)
                or any(palette[u] == palette[v] for u, v in edges)):
            raise ValueError("archived colouring fails on its literal union")
    if disjoint_unions != known.keys() or not overlap_unions <= disjoint_unions:
        raise ValueError("the overlap and archive comparison changed")
    observed = counts[False], counts[True], len(disjoint_unions), len(overlap_unions)
    if observed != (1024, 376, 389, 120):
        raise ValueError(f"unexpected page-bank counts {observed}")
    return dict(disjoint_maps=counts[False], overlap_maps=counts[True], archived_unions=len(known),
                distinct_overlap_unions=len(overlap_unions), new_overlap_unions=0)


def order38():
    root = archive(B / "2026-12-06-page-extension-exact/cases.json.gz")[3]["root"]
    marked = archive(B / "2026-12-06-seven-port38-closure/evidence.json.gz")
    n, first, second = read_pages(root)
    if n != 38 or first | second != set(map(tuple, marked["edges"])):
        raise ValueError("the two order-38 sources specify different roots")
    return root


def replay_order38(root, literal):
    receipt = search(root, [GROUP], nodes=3000)
    counts = verify(root, receipt)
    if counts["alignments"] != 40320 or counts["colourable"] != 40320:
        raise ValueError(f"incomplete order-38 replay {counts}")
    if literal:
        # Use actual permutations and the original donor edges, independently of both
        # the search envelope and the compact receipt check.
        _, first, second = read_pages(root)
        cover = {tuple(path): receipt["palettes"][i] for path, i in receipt["covered"]}
        for image in itertools.permutations(GROUP):
            palette = next(cover[image[:i]] for i in range(len(GROUP)) if image[:i] in cover)
            m = dict(zip(GROUP, image))
            if (any(palette[u] == palette[v] for u, v in first)
                    or any(palette[m.get(u, u)] == palette[m.get(v, v)] for u, v in second)):
                raise ValueError(f"literal colouring fails on {image}")
    return dict(**counts, visited=receipt["visited"], covered_prefixes=len(receipt["covered"]),
                distinct_palettes=len(receipt["palettes"]), literal_replay=literal)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export-root", action="store_true", help="print the two labelled donor pages as JSON")
    parser.add_argument("--literal", action="store_true", help="also check every one of the 8! concrete unions")
    args = parser.parse_args()
    root = order38()
    if args.export_root:
        print(json.dumps(root))
    else:
        print(json.dumps(dict(page_bank=replay_overlaps(), order38=replay_order38(root, args.literal)), indent=2))
