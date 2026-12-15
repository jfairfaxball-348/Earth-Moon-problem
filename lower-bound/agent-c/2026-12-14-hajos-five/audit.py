"""Check full permutations, overlap totals and all older graph matches."""

import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

import networkx as nx

from check import HERE, arm, build, stream

PREV = HERE.parent / "2026-12-14-hajos-overlap"
sys.path.insert(0, str(PREV))
from crosscheck import check_ledger, signature


def label(g):
    # Individualise twins by local rank. Any isomorphism can be made
    # order-preserving within the matched classes by transpositions.
    if "rank" in g.nodes[0]:
        return
    for x in g:
        g.nodes[x]["rank"] = (
            g.degree(x),
            sum(1 for y in g if y < x and not (set(g[x]) ^ set(g[y])) - {x, y}),
        )


def match(g, h):
    label(g)
    label(h)
    p = nx.vf2pp_isomorphism(g, h, node_label="rank")
    if p is None:
        return False
    assert set(p) == set(g) and set(p.values()) == set(h)
    for x in g:
        assert {p[y] for y in g[x]} == set(h[p[x]])
    return True


def tables(paths):
    rows = {}
    for name, path in zip(("forward", "reverse"), paths, strict=True):
        for line in path.read_text().splitlines():
            if not line[0].isdigit():
                continue
            k, n, *v = map(int, line.split())
            assert (
                len(v) == 6
                and 4 <= k <= 24
                and 10 <= n <= 44
                and (name, k, n) not in rows
            )
            rows[name, k, n] = v
    counts = Counter()
    table = []
    for k in range(4, 25):
        for n in range(10, 45):
            a, b = [rows.get((name, k, n), [0] * 6) for name in ("forward", "reverse")]
            assert a[0] == b[0] and a[4:] == b[4:]
            if a[-1]:
                counts[n, k] = a[-1]
            table.append([k, n, *a, *b])
    with (HERE / "coverage.csv").open(newline="") as f:
        saved = list(csv.reader(f))
    assert saved[1:] == [list(map(str, row)) for row in table]
    print("Overlap totals", [sum(col) for col in zip(*table)][2:])
    return counts


def compare(source, reverse, counts, queue=None):
    arms = [arm(row) for row in stream(source)]
    assert len(arms) == 11190
    buckets = defaultdict(list)

    def parse(path, create):
        result = Counter()
        cuts = 0
        for i, (g, m) in enumerate(stream(path)):
            e, x, y, _ = build(g, m, arms)
            cuts += set(e) == (set(x) ^ set(y))
            bucket = buckets[signature(g)]
            for index, h in bucket:
                if match(g, h):
                    break
            else:
                assert create
                bucket.append((i, g))
                index = i
            result[len(g), m[2], index] += 1
        assert cuts == 11
        return result

    first = parse(HERE / "rows.txt", True)
    assert first == parse(reverse, False)
    totals = Counter()
    for (n, k, i), m in first.items():
        totals[n, k] += m
    assert totals == counts and sum(totals.values()) == 5843
    assert sum(map(len, buckets.values())) == 2416
    print("Full permutations verified, including all 11 bridge deletions in both runs")
    old = {}
    for j, (g, _) in enumerate(stream(PREV / "residuals.txt")):
        for index, h in buckets.get(signature(g), ()):
            if index not in old and match(h, g):
                old[index] = j
    assert len(old) == 52
    print("Previous overlap matches", len(old))
    if queue:
        check_ledger(buckets, queue)
    return old


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    for key in ("arms", "reverse", "first_counts", "second_counts"):
        parser.add_argument(key, type=Path)
    parser.add_argument("--queue", type=Path)
    args = parser.parse_args()
    compare(
        args.arms,
        args.reverse,
        tables([args.first_counts, args.second_counts]),
        args.queue,
    )
