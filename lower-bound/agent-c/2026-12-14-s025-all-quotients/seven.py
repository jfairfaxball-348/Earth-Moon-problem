"""Two disjoint nonsingleton fibres on each 38-vertex parent."""

from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import prod

import networkx as nx
from check import HERE, verify


def bags_and_types(g):
    twins = defaultdict(list)
    for v in sorted(g):
        twins[frozenset(g[v]) | {v}].append(v)
    bags = sorted(twins.values())
    base = nx.empty_graph(len(bags))
    base.add_edges_from(
        (i, j) for i, j in combinations(base, 2) if g.has_edge(bags[i][0], bags[j][0])
    )
    for i, bag in enumerate(bags):
        union = set(bag).union(*(bags[j] for j in base[i]))
        assert all(set(g[v]) | {v} == union for v in bag)
    types = {}
    for group in nx.enumerate_all_cliques(nx.complement(base)):
        if len(group) >= 2:
            types[sum(1 << j for j in group)] = set(group)
    return bags, types


def neighbourhood(g, sites):
    return set().union(*(g[v] for v in sites))


def remainder(g, s, t):
    # Count edges with neither endpoint in s or t.
    cross = sum(len(t.intersection(g[v])) for v in s)
    return g.size() - sum(g.degree(v) for v in s | t) + cross


def survivors(g, w, counts):
    bags, types = bags_and_types(g)
    eights = [set(c) for c in nx.find_cliques(g) if len(c) == 8]
    stable = [set(c) for c in nx.find_cliques(nx.complement(w))]
    first = {a: {bags[j][0] for j in group} for a, group in types.items()}
    unsafe = {
        a for a, s in first.items() if any(c <= neighbourhood(g, s) for c in eights)
    }
    for a, b in combinations_with_replacement(sorted(types), 2):
        ways = prod(len(bags[j]) for j in types[a])
        ways *= prod(len(bags[j]) - (j in types[a]) for j in types[b])
        if not ways:
            continue
        ways, rem = divmod(ways, 1 + (a == b))
        assert not rem
        counts["partitions"] += ways
        if a in unsafe or b in unsafe:
            continue
        counts["after K8"] += ways
        s = first[a]
        t = {bags[j][int(j in types[a])] for j in types[b]}
        assert not s & t
        n = len(g) + 2 - len(s) - len(t)
        x, y = neighbourhood(g, s), neighbourhood(g, t)
        adjacent = bool(x & t)
        x, y = x - t, y - s
        m = remainder(g, s, t) + len(x) + len(y) + adjacent
        if m > 6 * n - 12:
            continue
        counts["after Euler"] += ways
        spokes = sum(max(len(c & z) for c in stable) for z in (x, y))
        if remainder(w, s, t) + spokes > 4 * n - 8:
            continue
        counts["after spokes"] += ways
        if adjacent and any(len(c) >= 7 for c in nx.find_cliques(g.subgraph(x & y))):
            continue
        counts["after K9"] += ways
        h = verify.quotient(verify.quotient(g, sorted(s)), sorted(t))
        assert len(h) == n and h.size() == m and not nx.number_of_selfloops(h)
        assert set(h[min(s)]) - {min(t)} == x and set(h[min(t)]) - {min(s)} == y
        yield a, b, h


def cases():
    rows = verify.read(verify.PACKING / "certificate.json")
    drops = [[(0, 2)]] * 4 + [[(0, 1)], [(0, 2), (0, 9)], [(0, 2), (0, 9)]]
    for i, (row, drop) in enumerate(zip(rows, drops, strict=True)):
        g = nx.Graph([tuple(e) for e in row["edges"]])
        assert set(g) == set(range(38)) and max(map(len, nx.find_cliques(g))) == 8
        col = [j for j, k in enumerate(row["column_sizes"]) for _ in range(k)]
        w = nx.empty_graph(38)
        w.add_edges_from(
            (x, y)
            for x, y in g.edges
            if col[x] != col[y] and tuple(sorted((col[x], col[y]))) not in drop
        )
        assert not any(nx.triangles(w).values())
        yield i, g, w


def check():
    library = verify.obstruction_library()
    assert sum(verify.seven().values()) == 57662
    records = verify.read(HERE / "seven_maps.json")
    extra = {(i, a, b): (tag, img) for i, a, b, tag, img in records}
    assert len(extra) == len(records) == 23
    total = Counter()
    for i, g, w in cases():
        counts = Counter()
        for a, b, h in survivors(g, w, counts):
            tag, img = extra.pop((i, a, b))
            verify.check_map(h, tag, img, library)
            counts["maps"] += 1
        print(i, dict(counts))
        total.update(counts)
    assert not extra and total["after K9"] == 3304
    print("Seven totals", dict(total))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()
