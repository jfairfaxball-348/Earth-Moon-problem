"""Component constraints imposed on one fixed frame by separate protected folds."""
import argparse
import base64
import gzip
from itertools import combinations
import json
from pathlib import Path
import sys

from verify_links import HERE, graph_digest, pair, require, restricted


ROOT = HERE.parents[2]
CASES = [
    ("0004-A-65-368", 65, 368, "curated", [(5, 9), (6,), (4, 5)]),
    ("0930-103-583", 103, 583, "odd_cycle_replayed", [(3,), (3,), (3,), (3,), (3, 4)]),
    ("0932-103-593", 103, 593, "all_probes_actual", [(5,), (2, 4), (5, 6), (1,), (3, 7)]),
    ("0937-103-593", 103, 593, "odd_cycle_alternate_replayed", [(2, 6), (3,), (1, 2), (2, 6), (3,)]),
]


def clique(vertices, edges):
    return all(pair(u, v) in edges for u, v in combinations(vertices, 2))


def check_star_returns(edges, frame, borrow, groups):
    # A separate proof. Use only disjoint 11-site subgraphs and the frame.
    used = set(frame)
    repaired = restricted(edges, frame)
    for i, neighbours in enumerate(groups):
        a, b, probe = (11 + 6*i, 35 + 12*i, i) if borrow == 3 else (13 + 6*i, 49 + 12*i, 8 + i)
        hubs = {a+1, a+2, b-5, b-2, b-1}
        rim = [a+3, a+4, b-6, b-3, b-4]
        sites = hubs | set(rim) | {a}
        require(len(sites) == 11 and not sites & used and borrow not in sites,
                "overlapping supports")
        used |= sites
        require(clique(hubs, edges) and all(pair(u, v) in edges for u in hubs | {a} for v in rim)
                and all(pair(u, v) in edges for u, v in zip(rim, rim[1:] + rim[:1])),
                "missing internal return edge")
        for v in neighbours:
            require({probe, v} <= frame and
                    all(pair(u, probe) in edges or pair(u, v) in edges for u in sites - {a}),
                    "incomplete ten-site cover")
            repaired.add(pair(probe, v))
    require((len(frame) >= 9 and clique(frame, repaired)) or len(repaired) > 6*len(frame) - 12,
            "restored frame lacks a density or clique obstruction")


def obligations(edges, frame, borrow, groups):
    gaps = set()
    for i, neighbours in enumerate(groups):
        a, b, probe = (11 + 6*i, 35 + 12*i, i) if borrow == 3 else (13 + 6*i, 49 + 12*i, 8 + i)
        removed = {borrow, a + 5, *range(b + 1, b + 6)}
        require(len(removed) == 7 and not (removed | {a, b}) & frame and
                (a, b) not in edges and all(clique(removed | {v}, edges) for v in [a, b]),
                "bad protected fold")
        # Start afresh for each arm. Only the frame is common to the arguments.
        image = {pair(a if u == b else u, a if v == b else v)
                 for u, v in edges if not removed & {u, v}}
        q = {a, a+1, a+2, b-6, b-5, b-3, b-2, b-1}
        require(len(q) == 8 and not q & (removed | frame | {b}) and clique(q, image),
                "missing private eight-clique")
        for v in neighbours:
            require({probe, v} <= frame and pair(probe, v) not in edges and
                    all(pair(w, probe) in image or pair(w, v) in image for w in q),
                    "missing terminal contact")
            gaps.add(pair(probe, v))
    return gaps


def cap(n):
    return 3*n - 6 if n >= 3 else n - 1


def partitions(sites, budget):
    # Enumerate by the block containing the first remaining site. The other
    # blocks together have capacity at most that of a single block.
    if not sites:
        yield ()
        return
    n = len(sites)
    for k in range(n, 0, -1):
        loss = cap(n) - cap(k) - (cap(n-k) if n > k else 0)
        if loss > budget:
            continue
        for rest in combinations(sites[1:], k-1):
            block = frozenset((sites[0], *rest))
            left = [u for u in sites if u not in block]
            for p in partitions(left, budget-loss):
                yield (block,) + p


def has_k33(cut):
    adj = {}
    for u, v in cut:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    return any(len(x & y & z) >= 3 for x, y, z in combinations(adj.values(), 3))


def possible_pairs(frame, edges, gaps):
    m = cap(len(frame))
    slack = 2*m - len(edges)
    options = []
    for p in partitions(sorted(frame), slack):
        loss = m - sum(cap(len(block)) for block in p)
        same = set().union(*(set(combinations(sorted(block), 2)) for block in p))
        unmet = gaps & same
        if unmet and slack - loss < 3:
            continue
        cut = edges - same
        if len(cut) > m or has_k33(cut):
            continue
        for cost, q, other, need in options:
            if loss + cost <= slack and not cut & other and not unmet & need:
                yield q, p
        # A repeated partition either cuts a real edge twice or fails
        # some obligation because both copies consist of one block.
        require(cut or unmet, "unexpected repeated partition")
        options.append((loss, p, cut, unmet))


def check(row, case):
    key, n, m, record, groups = case
    edges = set(map(tuple, row["edges"]))
    require(row["id"] == key and row["n"] == n and len(edges) == len(row["edges"]) == m and
            all(0 <= u < v < n for u, v in edges) and graph_digest(n, edges) == row["sha256"],
            "invalid input")
    word = row["coloring"]
    require(len(word) == n and len(set(word)) == 10 and all(word[u] != word[v] for u, v in edges),
            "bad ten-colouring")
    borrow = 3 if n == 65 else 0
    frame = set(range(11 if n == 65 else 13)) - {borrow}
    check_star_returns(edges, frame, borrow, groups)
    gaps = obligations(edges, frame, borrow, groups)
    core = restricted(edges, frame)
    pairs = list(possible_pairs(frame, core, gaps))
    if record == "odd_cycle_replayed":
        require(len(pairs) == 1 and len(core) == 55, "expected exactly one component pair")
        p, q = sorted(pairs[0], key=len)
        require(p == (frame,) and sorted(q, key=len) == [{3, 4}, frame - {3, 4}],
                "wrong forced components")
        u = {1, 2, 5, 6, 7}
        require(clique(u | {0, 3, 4}, edges), "missing universal contacts")
        # In the connected triangulation, 3 has exactly the five neighbours U.
        # Its edge to 4 is forced into the other page. The five strong ring
        # edges on U leave a triangle-free complement for the weak page.
        require({v for v in frame if pair(3, v) in core} == u | {4}, "wrong ring")
        ring = set(zip(range(4), range(1, 5))) | {(0, 4)}
        require(not has_triangle(ring) and not has_triangle(set(combinations(range(5), 2)) - ring),
                "ring or complement contains a triangle")
    else:
        require(not pairs, "component assignments survive")
    print(key, "frame", len(frame), len(core), "obligations", len(gaps),
          "component pairs", len(pairs), "excluded")


def has_triangle(edges):
    return any(clique(t, edges) for t in combinations(range(5), 3))


def check_sources(rows):
    sys.path.insert(0, str(ROOT / "tools"))
    from earth_moon_inventory import read_records
    packet = next(d for label, d in read_records(ROOT / "research/AI_AGENT_A_SEARCH_LOG.md")
                  if label == "fence 150")
    for row, case in zip(rows[1:], CASES[1:], strict=True):
        source = packet[case[3]]
        require(source["n"] == row["n"] and source["edges"] == row["edges"], "A source differs")
    path = (ROOT / "research/ai-agent-b/2026-12-07-draw-a-literal-tetrahedron-across-roomy-banks"
            / "roomy-real-K4-and-31-control.json.gz.b64")
    b = json.loads(gzip.decompress(base64.b64decode(path.read_bytes())))
    small = set(map(tuple, rows[0]["edges"]))
    t = b["literal"]["target"]
    big = set(map(tuple, t["edges"]))
    require(b["peeled_source"]["edges"] == rows[0]["edges"] and t["n"] == 65 and
            len(big) == len(t["edges"]) == 371 and big == small | {(37, 52), (37, 59), (52, 59)},
            "B source or tetrahedron differs")
    print("Original sources match, including containment in B 65/371")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources", action="store_true")
    parser.add_argument("--queue", type=Path)
    args = parser.parse_args()
    rows = json.loads(gzip.decompress((HERE / "component-inputs.json.gz").read_bytes()))
    for row, case in zip(rows, CASES, strict=True):
        check(row, case)
        if args.queue:
            path = args.queue / "inputs" / (row["id"] + ".json")
            d = json.loads(path.read_text(encoding="utf-8"))
            require(d["num_vertices"] == row["n"] and d["edges"] == row["edges"], "queue differs")
    if args.sources:
        check_sources(rows)
    seen = {json.loads(line)["sha256"] for name in ("obstructions.jsonl.gz", "exterior-folds.jsonl.gz")
            for line in gzip.open(HERE / name)}
    require(len(seen) == 419 and len(seen | {r["sha256"] for r in rows}) == 421,
            "wrong archive overlap")


if __name__ == "__main__":
    main()
