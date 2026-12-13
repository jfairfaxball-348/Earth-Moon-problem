"""Check the twelve native seeds and every single-edge deletion on their source labels."""
import base64
from collections import Counter
import gzip
import hashlib
from itertools import combinations
import json

from verify_links import HERE, pair, require, restricted
from verify_shadows import pages


def seeds():
    path = HERE.parents[2] / "research/AI_AGENT_A_SEARCH_LOG.md"
    data = path.read_text(encoding="utf-8")
    tag = "critical_banks_1310.b85</summary>"
    require(data.count(tag) == 1, "cannot identify source")
    fence = chr(96)*3
    block = data.split(tag, 1)[1].split(fence + "text", 1)[1].split(fence, 1)[0].strip() + "\n"
    require(hashlib.sha256(block.encode("ascii")).hexdigest() ==
            "6b5c81b88097625fb58f0fd5a17c6715ac1e7a3fe8ca3c50cecc979cd05ed762",
            "critical-bank packet changed")
    return json.loads(gzip.decompress(base64.b85decode("".join(block.split()))))["critical"]


def critical(row):
    n = row["n"]
    w = set(range(n))
    edges = set(map(tuple, row["edges"]))
    require(len(edges) == len(row["edges"]) and edges == pages(row)
            and all(0 <= u < v < n for u, v in edges), "invalid seed")
    q = row["clique"]
    require(len(q) == len(set(q)) == 8 and set(q) <= w and
            len(restricted(edges, set(q))) == 28, "bad symmetry pins")
    word = dict(zip(q, range(8)))

    def extend():
        if len(word) == n:
            return True
        u = min(w - word.keys())
        forbidden = {c for v, c in word.items() if pair(u, v) in edges}
        for c in set(range(8)) - forbidden:
            word[u] = c
            if extend():
                return True
            del word[u]
        return False

    require(not extend(), "seed admits an eight-colouring")

    def valid(a, k, es):
        return len(a) == n and len(set(a)) <= k and all(a[u] != a[v] for u, v in es)

    require(valid(row["word9"], 9, edges), "bad seed word")
    for u, v in edges:
        require(valid(row["edge_words"][f"{u}_{v}"], 8, edges-{(u, v)}), "bad deletion word")
    adj = [{v for v in w if pair(u, v) in edges} for u in w]
    require(min(map(len, adj)) >= 8 and len(set(map(frozenset, adj))) == n, "degree or twin failure")
    return edges, adj


def cost_table(w, adj):
    # Any group T with a non-full neighbourhood avoids N(v) for at least one v.
    table = {}
    for v in w:
        allowed = w - adj[v]
        for k in range(1, len(allowed)+1):
            for t in combinations(sorted(allowed), k):
                table[t] = len(set().union(*(adj[u] for u in t))) - k - 5
    return table


def check_sulanke(w, edges, cut, adj, costs):
    # The only seed here whose cone after one deletion fits Euler's bound.
    require(len(w) == 11 and len(edges) == 49, "wrong compact seed")
    hubs = {u for u in w if len(adj[u]) + (u in cut) == 10}
    rim = w - hubs
    cycle = restricted(edges | {cut}, rim)
    require(len(hubs) == 6 and len(cycle) == 5 and
            all(sum(v in e for e in cycle) == 2 for v in rim), "bad pentagon")
    if set(cut) <= hubs:
        require(min(costs.values()) >= 1, "hub gap may admit a group")
        return "hub"
    # Otherwise a universal neighbour is impossible by a retained eight-clique.
    cliques = [set(q) for q in combinations(sorted(w), 8) if len(restricted(edges, set(q))) == 28]
    require(cliques, "no retained eight-clique")
    possible = {u for t, cost in costs.items() if cost == 0 for u in t}
    require(any(len(q & possible) <= 1 for q in cliques), "no eight-clique with too few shadows")
    return "rim" if set(cut) <= rim else "spoke"


def check_equality(n):
    # Test Gallai's equality models for k=9, p=5,6. The two parts of
    # the larger clique can be put in consecutive order by a relabelling.
    p = n - 9
    w, hubs = set(range(n)), set(range(8-p))
    a, b = n-2, n-1
    small = set(range(8-p, 7))
    big = set(range(7, n-2))
    counts = Counter()

    def complete(s):
        return set(combinations(sorted(s), 2))

    for size in range(1, p):
        d = complete(small | {a}) | complete(small | {b}) | complete(big)
        d.update((v, a if v < 7+size else b) for v in big)
        g = d | {e for e in complete(w) if set(e) & hubs}
        require(len(g) == {14: 65, 15: 68}[n], "bad equality model")
        cover = (small | {a}, big, hubs | {b})
        require(set().union(*cover) == w and all(complete(s) <= g for s in cover),
                "bad independence bound")
        blocks = (big, small | {a}, small | {b})
        for u, v in g:
            h = (g - {(u, v)}) | {(i, n) for i in w}
            if not {u, v} <= hubs:
                require(any(complete(q | hubs | {n}) <= h for q in blocks), "expected a K9")
                counts["clique"] += 1
                continue
            guards = [(hubs - {u, v}) | {n} | q for q in blocks]
            require(all(len(q) == 7 and complete(q | {u}) | complete(q | {v}) <= h
                        for q in guards), "invalid seven-clique")
            ext = w - hubs
            require(all({pair(u, i), pair(v, i)} <= h and any(i not in q for q in guards)
                        for i in ext), "spoke constraint missing")
            seen = {a}
            for _ in ext:
                for i, j in d:
                    if {i, j} & seen and any(not q & {i, j} for q in guards):
                        seen.update([i, j])
            # Opposite layers leave u and v respectively with at most
            # len(hubs)-1 neighbours on those layers, forcing a deficit.
            loss = 3 - (len(hubs)-1)
            require(seen == ext and 6*(n+1)-12-len(h) < 2*loss, "insufficient forced deficit")
            counts["spokes"] += 1
    expected = {14: {"clique": 248, "spokes": 12}, 15: {"clique": 335, "spokes": 5}}
    require(counts == expected[n], "equality coverage differs")
    print(f"Order {n}, all {sum(counts.values())} equality cuts with universal neighbour:", dict(counts))


def main():
    rows = seeds()
    counts = Counter()
    minima = Counter()
    for row in rows:
        edges, adj = critical(row)
        n = len(adj)
        w = set(range(n))
        for u, v in edges:
            local = adj.copy()
            local[u] = adj[u] - {v}
            local[v] = adj[v] - {u}
            costs = cost_table(w, local)
            minima[min(costs.values())] += 1
            require(min(costs.values()) >= 0, "negative proxy cost")
            if n <= 13 and len(edges) >= 5*n - 4:
                counts["dense"] += 1
            else:
                cut = (u, v)
                counts[check_sulanke(w, edges-{cut}, cut, local, costs)] += 1
    require(len(rows) == 12 and counts == {"dense": 679, "hub": 15, "spoke": 30, "rim": 5},
            "wrong seed coverage")
    print("Twelve nine-critical inputs and 729 deletions checked:", dict(counts))
    print("Minimum proxy cost by deletion:", dict(minima))
    check_equality(14)
    check_equality(15)


if __name__ == "__main__":
    main()
