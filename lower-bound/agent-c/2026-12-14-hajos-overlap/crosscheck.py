"""Check the two label traversals with full, uncompressed permutations."""

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

import networkx as nx
from certify import HERE, PREV, recover, stream


def signature(g):
    # A deterministic bucket only. A hash never verifies a permutation.
    return tuple(sorted(tuple(sorted(g.degree(v) for v in g[u])) for u in g))


def match(g, h):
    if len(g) != len(h) or g.size() != h.size():
        return False
    p = nx.vf2pp_isomorphism(g, h)
    if p is None:
        return False
    assert set(p) == set(g) and set(p.values()) == set(h)
    for i in g:
        assert {p[j] for j in g[i]} == set(h[p[i]])
    return True


def check_ledger(groups, queue):
    # Optional local check of the independent lower-bound queue.
    table = HERE.parents[2] / "validation/lower-bound/solver-verdicts/verdicts.jsonl"
    ledger = list(map(json.loads, table.read_bytes().splitlines()))
    paths = [
        (queue, r) for r in json.loads((queue / "queue.json").read_bytes())["entries"]
    ]
    extra = json.loads((queue / "ledger-extra.json").read_bytes())
    paths += [(queue / extra["directory"], r) for r in extra["entries"]]
    possible = {(len(g), g.size()) for bucket in groups.values() for _, g in bucket}
    seen = set()
    eligible = 0
    for base, r in paths:
        key = r["labelled_sha256"]
        if (r["vertices"], r["edges"]) not in possible:
            continue
        raw = (base / r["input"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == r["input_sha256"]
        m = json.loads(raw)
        g = nx.empty_graph(m["num_vertices"])
        g.add_edges_from(m["edges"])
        encoded = json.dumps([len(g), sorted(g.edges)], separators=(",", ":")).encode()
        assert hashlib.sha256(encoded).hexdigest() == key
        seen.add(key)
        eligible += 1
        for index, h in groups.get(signature(g), ()):
            if match(g, h):
                print("Also in the queue", r["id"], index)
    # The ledger also includes structural rows outside the solver queues.
    expected = {r["labelled_sha256"] for r in ledger if (r["n"], r["m"]) in possible}
    assert expected <= seen
    print("Ledger rows", len(ledger), "inputs of matching order and size", eligible)


def compare(forward, queue):
    groups = defaultdict(list)
    types = Counter()

    def read(path, create):
        numbers = Counter()
        for i, (g, m) in enumerate(stream(path)):
            recover(g, m)
            bucket = groups[signature(g)]
            for index, h in bucket:
                if match(g, h):
                    break
            else:
                assert create, (path, i)
                bucket.append((i, g))
                index = i
                types[len(g), 6 * len(g) - 12 - g.size()] += 1
            k, h = m[9:11]
            numbers[len(g), k, h, index] += 1
        return numbers

    first = read(HERE / "residuals.txt", True)
    assert sum(types.values()) == 429
    sample = read(PREV / "sample.txt", False)
    assert len({k[-1] for k in sample}) == 83
    print("Verified 549 old rows on 83 types within the new census")
    if forward:
        assert first == read(forward, False)
        print("Both traversals agree by order, ordered overlaps, type and multiplicity")
    print("Types by order and deficit", sorted(types.items()))
    if queue:
        check_ledger(groups, queue)


def counts(paths):
    rows = {}
    for name, path in zip(("reverse", "forward"), paths, strict=True):
        for line in path.read_text().splitlines():
            if not line[0].isdigit():
                continue
            n, k, h, *cols = map(int, line.split())
            assert len(cols) == 6
            assert (name, n, k, h) not in rows
            rows[name, n, k, h] = cols
    pairs = [
        (k, h)
        for k in range(6, 11)
        for h in range(6, 11)
        if k + h >= 16 and max(k, h) >= 9
    ]
    assert len(pairs) == 14 and len(rows) == 2 * 18 * 14
    with (HERE / "coverage.csv").open(newline="") as f:
        table = list(csv.reader(f))
    assert table[1:] == [[str(v) for v in (*key, *rows[key])] for key in sorted(rows)]
    for k, h in pairs:
        totals = []
        for name in ("reverse", "forward"):
            totals.append(
                [
                    sum(rows[name, n, k, h][col] for n in range(10, 28))
                    for col in range(6)
                ]
            )
        assert totals[0][4] == totals[1][4]
        print(k, h, *totals)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("--forward", type=Path)
    parser.add_argument("--counts", type=Path, nargs=2, metavar=("REVERSE", "FORWARD"))
    parser.add_argument("--queue", type=Path)
    args = parser.parse_args()
    if args.counts:
        counts(args.counts)
    compare(args.forward, args.queue)
