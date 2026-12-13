"""Search for local Euler, connectivity and isolate obstructions."""
import argparse
import json
from pathlib import Path

import networkx as nx

from find_link import mask, members


def find(n, edges):
    g = nx.empty_graph(n)
    g.add_edges_from(edges)
    adj = [mask(g[u]) for u in g]
    cliques = list(nx.find_cliques(g))
    eights = [mask(q) for q in cliques if len(q) == 8]
    visited = set()

    def dense(s):
        while s not in visited and s.bit_count() >= 6:
            visited.add(s)
            d = [((adj[v] & s).bit_count(), v) for v in members(s)]
            gap = 6*len(d) - 12 - sum(a for a, v in d)//2
            if gap <= 4:
                yield s, gap
            a, v = min(d)
            if a > 6:
                return
            s ^= 1 << v

    def supports():
        yield (1 << n) - 1
        for v in g:
            yield adj[v] | (1 << v)
        for q in cliques:
            if len(q) < 5:
                continue
            t = mask(q)
            nbr = 0
            for u in q:
                nbr |= adj[u]
            for k in (len(q)-1, len(q)-2, 3):
                yield t | mask(v for v in members(nbr & ~t) if (adj[v] & t).bit_count() >= k)
        for q in eights:
            yield mask(v for v in g if adj[v] & q)
            for v in members(q):
                yield adj[v] | q
        for q in eights:
            outside = ((1 << n) - 1) ^ q
            yield outside
            for v in members(q):
                yield outside | (1 << v)
                yield (adj[v] & outside) | (1 << v)

    for t in supports():
        for s, gap in dense(t):
            if gap < 0:
                return {"density": list(members(s))}
            choices = s
            witnesses = []
            for q in sorted(eights):
                if (q & s).bit_count() > max(0, 2-gap):
                    continue
                contacts = [adj[v] & s & ~q for v in members(q)]
                if not all(contacts):
                    continue
                if gap > 2:
                    singles = 0
                    for row in contacts:
                        if row.bit_count() == 1:
                            singles |= row
                    if choices & singles == choices:
                        continue
                    choices &= singles
                witnesses.append(list(members(q)))
                if gap <= 2 or not choices:
                    return {"s": list(members(s)), "cliques": witnesses}
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graph", type=Path)
    args = parser.parse_args()
    d = json.loads(args.graph.read_text(encoding="utf-8"))
    print(json.dumps(find(d["num_vertices"], d["edges"])))


if __name__ == "__main__":
    main()
