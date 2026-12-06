"""Replay the colouring cover, real page pairs and outstanding prefixes of a search."""

import argparse
import collections
import json
import math
import sys
from pathlib import Path

from page_alignment import TOOLS, page_digest, read_pages, validate_groups, validate_pages


def domains(n, groups, prefix):
    """Reconstruct a partial bijection without using the search's edge envelope."""
    order = [(i, v) for i, group in enumerate(groups) for v in group[:-1]]
    if len(prefix) > len(order):
        raise ValueError("prefix too long")
    left = [set(group) for group in groups]
    fixed = {}
    for (i, v), target in zip(order, prefix):
        if type(target) is not int or target not in left[i]:
            raise ValueError("illegal partial bijection")
        left[i].remove(target)
        fixed[v] = target
    destinations = [{v} for v in range(n)]
    for group, available in zip(groups, left):
        for v in group:
            destinations[v] = {fixed[v]} if v in fixed else available
    return destinations, math.prod(math.factorial(len(available)) for available in left)


def verify(data, receipt):
    n, first, second = read_pages(data)
    if n != receipt["n"] or page_digest(n, first, second) != receipt["pages_sha256"]:
        raise ValueError("receipt belongs to a different pair of labelled pages")
    validate_pages(n, first, second)
    k, groups, root = receipt["colours"], receipt["groups"], receipt["prefix"]
    if type(k) is not int or k < 1:
        raise ValueError("invalid colour count")
    validate_groups(n, groups)
    _, total = domains(n, groups, root)
    palettes = receipt["palettes"]
    for palette in palettes:
        if len(palette) != n or any(type(c) is not int or not 0 <= c < k for c in palette):
            raise ValueError("invalid palette")
        if any(palette[u] == palette[v] for u, v in first):
            raise ValueError("palette clashes on the first page")

    counts = collections.Counter(colourable=0, unresolved=0, pending=0)
    paths = []

    def claim(prefix, category):
        if prefix[:len(root)] != root:
            raise ValueError("prefix outside the selected domain")
        dest, size = domains(n, groups, prefix)
        paths.append(tuple(prefix))
        counts[category] += size
        return dest, size

    for prefix, index in receipt["covered"]:
        dest, _ = claim(prefix, "colourable")
        if type(index) is not int or not 0 <= index < len(palettes):
            raise ValueError("unknown palette")
        palette = palettes[index]
        for u, v in second:
            if any(a != b and palette[a] == palette[b] for a in dest[u] for b in dest[v]):
                raise ValueError("palette clashes on a possible second-page edge")
    for lead in receipt["leads"]:
        dest, size = claim(lead["prefix"], "unresolved")
        if size != 1:
            raise ValueError("a concrete lead needs a full bijection")
        perm = [next(iter(row)) for row in dest]
        moved = {tuple(sorted((perm[u], perm[v]))) for u, v in second}
        if read_pages(lead) != (n, first, moved-first):
            raise ValueError("a lead does not match its disjoint labelled pages")
    for prefix in receipt["pending"]:
        claim(prefix, "pending")
    paths.sort()
    if any(b[:len(a)] == a for a, b in zip(paths, paths[1:])):
        raise ValueError("overlapping receipt prefixes")
    if sum(counts.values()) != total:
        raise ValueError("receipt does not account for every alignment")
    return dict(alignments=total, colours=k, **counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("--cnf", type=int, metavar="LEAD", help="emit the plain colouring CNF for this lead")
    args = parser.parse_args()
    data = json.loads(args.pages.read_text())
    receipt = json.loads(args.receipt.read_text())
    counts = verify(data, receipt)
    if args.cnf is None:
        print(json.dumps(counts))
    else:
        if not 0 <= args.cnf < len(receipt["leads"]):
            parser.error("lead index outside the receipt")
        sys.path.insert(0, str(TOOLS))
        from s024_layer_first import color_cnf
        n, first, second = read_pages(receipt["leads"][args.cnf])
        sys.stdout.write(color_cnf(n, first | second, receipt["colours"]))
