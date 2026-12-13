"""Finite hypotheses for the arbitrary pooled-shadow theorems in SHADOWS.md."""
from collections import Counter
from itertools import combinations, product
import json

from verify_links import HERE, pair, require, restricted


B = HERE.parents[2] / "lower-bound/agent-b"


def pages(row):
    a, b = [{pair(*e) for e in layer} for layer in row["pages"]]
    require(not a & b and len(a | b) == sum(map(len, row["pages"])), "repeated page edge")
    return a | b


def expansion(w, edges):
    # Open neighbourhood union, which can intersect the original set.
    n = len(w)
    adj = {u: {v for v in w - {u} if pair(u, v) in edges} for u in w}
    checked = 0
    for k in range(1, n+1):
        for t in combinations(sorted(w), k):
            contacts = set().union(*(adj[u] for u in t))
            require(len(contacts) >= min(n, k+6), "neighbourhood expansion fails")
            checked += 1
    require(checked == 2**n-1, "missing proxy group")


def compact():
    c = list(range(6, 11))
    return ({pair(u, v) for u, v in combinations(range(6), 2) if (u, v) != (0, 1)}
            | set(product(range(6), c))
            | {pair(u, v) for u, v in zip(c, c[1:] + c[:1])})


def check_rolling():
    tile = compact()
    require(len(tile) == 49, "wrong cap size")
    expansion(set(range(11)), tile)
    path = B / "2026-12-12-direct-rolling-rank9/donors.json"
    orders = []
    for row in json.loads(path.read_text(encoding="utf-8"))["donors"]:
        edges = pages(row)
        m = {int(k): v for k, v in row["steps"][-1]["tile_map"].items()}
        require(set(m) == set(range(11)) and len(set(m.values())) == 11 and
                set(m.values()) <= set(range(row["n"])), "bad cap map")
        require({pair(m[u], m[v]) for u, v in tile} <= edges, "missing final cap")
        orders.append(row["n"])
    require(orders == [21, 29, 37, 45, 53, 61], "wrong rolling donors")
    print("Each rolling sample contains a forbidden terminal block:", orders)


def check_tile():
    # Inside W, no two shadowed vertices can use the same proxy, by the
    # K8 and K7 joined to three vertices arguments. Enumerate the remaining
    # local subsets. The restriction only needs a fixed copy of K9 minus xy.
    w = set(range(9))
    x, y = 0, 1
    edges = set(combinations(range(9), 2)) - {(x, y)}
    counts = Counter()
    for k in range(10):
        for t in combinations(range(9), k):
            if min(len(set(t)-{x}), len(set(t)-{y})) < 2:
                counts["K9"] += 1
                continue
            sites = set(t)
            m = len(edges) + 9 + sum(len({e for e in edges if v in e}) for v in sites)
            slack = 6*(10+k)-12-m
            require(slack <= 0, "tile has unexpected slack")
            if slack < 0:
                counts["Euler"] += 1
            else:
                require(w - sites and ((len(sites - {x, y}), len(sites & {x, y}))
                                       in {(2, 0), (1, 2)}), "unexpected equality case")
                counts["triangulated"] += 1
    require(sum(counts.values()) == 512 and counts["triangulated"] == 28, "incomplete tile coverage")
    print("K9 minus one edge:", dict(counts))


def check_mixed():
    path = B / "2026-12-12-hybrid-repaired-hub-seam"
    row = json.loads((path / "mixed-repair.json").read_text(encoding="utf-8"))["joins"][-1]
    edges = pages(row)
    require(row["n"] == 87 and len(edges) == 410 and all(0 <= u < v < 87 for u, v in edges),
            "wrong parent")
    left = set(range(11))
    right = {12, *range(19, 29)}
    middle = {11, *range(13, 19)}
    require(len(left | right | middle) == 29 and len(restricted(edges, middle)) == 21 and
            (2, 12) in edges, "bad frame")
    for side in [left, right]:
        require(len(restricted(edges, side)) == 5*len(side)-7 == 48, "wrong side density")
        expansion(side, edges)
        require(all(any(pair(v, u) in edges for u in side) for v in middle),
                "clique vertex missing a side contact")
    # Independently check that the revised labelled graph uses this parent.
    target = json.loads((path / "shadowed-tails.json").read_text(encoding="utf-8"))
    chosen = [51, 52, 83]
    z = 90
    lifted = edges | {(v, z) for v in range(z) if v not in chosen}
    for p, v in enumerate(chosen, 87):
        lifted.update((u, p) for u in range(87) if pair(u, v) in edges)
    require(target["n"] == 91 and len(lifted) == len(target["edges"]) == 521 and
            lifted == set(map(tuple, target["edges"])), "actual shadow edges differ")
    print("87/410: verified 29-site obstruction, both expansion tables and the literal 91/521 lift")


if __name__ == "__main__":
    check_mixed()
    check_tile()
    check_rolling()
