"""Check the nine-flexibility certificates.

For every graph H in certificates.json.gz the script checks that:

1. the two layers are simple, edge-disjoint and planar (NetworkX planarity test);
2. every stored colouring is a proper colouring of H = layer 1 + layer 2 with
   colours 0..8;
3. every pair of nonadjacent vertices gets different colours in at least one of
   the stored colourings.

Item 3 means H + uv is 9-colourable for every nonadjacent pair uv. So no graph
here becomes 10-chromatic when one edge is added, wherever the edge goes.
Item 3 uses only the stored colourings, with no SAT solver involved.

    python validation/lower-bound/nine-flexibility/check.py
"""
import gzip
import json
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent


def main():
    data = json.loads(gzip.open(HERE / "certificates.json.gz", "rt").read())
    k = data["colours"]
    assert k == 9
    total_pairs = 0
    for cert in data["certificates"]:
        n = cert["n"]
        l1, l2 = ({tuple(sorted(e)) for e in layer} for layer in cert["layers"])
        assert not (l1 & l2), cert["id"]
        for layer in (l1, l2):
            assert all(0 <= u < v < n for u, v in layer), cert["id"]
            g = nx.Graph(); g.add_nodes_from(range(n)); g.add_edges_from(layer)
            assert nx.check_planarity(g)[0], cert["id"]
        edges = l1 | l2
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v); adj[v].add(u)
        colourings = cert["colourings"]
        assert colourings and not cert["forced"] and not cert["unknown"], cert["id"]
        for col in colourings:
            assert len(col) == n and all(0 <= c < k for c in col), cert["id"]
            assert all(col[u] != col[v] for u, v in edges), cert["id"]
        for u in range(n):
            for v in range(u + 1, n):
                if v in adj[u]:
                    continue
                total_pairs += 1
                assert any(col[u] != col[v] for col in colourings), (cert["id"], u, v)
    print(f"{len(data['certificates'])} biplanar graphs, {total_pairs} nonadjacent pairs: "
          f"every pair is separated by a stored proper 9-colouring")


if __name__ == "__main__":
    main()
