"""Check the partial split certificates in splits/.

Each certificate lists two edge sets (layers) and a set of unplaced edges for one route H
candidate (or for the tight 28-vertex subgraph of 0890). The check is exact and uses only the
repository's own candidate graphs and networkx:

  1. every listed edge is an edge of the candidate (of the induced subgraph, for the tight one);
  2. the two layers and the unplaced set are pairwise disjoint and together are all the edges;
  3. each layer is planar (networkx.check_planarity).

A certificate with u unplaced edges proves beta(G) <= u: deleting the unplaced edges leaves a
biplanar graph. It says nothing about a lower bound on beta, so it neither refutes nor splits
any candidate.

Usage: python validation/lower-bound/flip-annealing/verify_splits.py
"""
import glob
import json
import os
import sys

import networkx as nx

HERE = os.path.dirname(os.path.abspath(__file__))
ROUTE_H = os.path.join(HERE, "..", "route-h")


def candidate_edges(cert):
    gid = cert["graph"]
    if gid.startswith("0890-91-522 tight"):
        g = json.load(open(os.path.join(ROUTE_H, "graphs", "0890-91-522.json")))
        scan = [r for r in json.load(open(os.path.join(ROUTE_H, "budget-scan.json")))
                if r["id"].startswith("0890")][0]
        tight = max((t for t in scan["tight_sets"] if len(t) >= 3), key=len)
        keep = set(tight)
        return {tuple(sorted(e)) for e in g["edges"] if e[0] in keep and e[1] in keep}
    g = json.load(open(os.path.join(ROUTE_H, "graphs", gid + ".json")))
    return {tuple(sorted(e)) for e in g["edges"]}


def check(path):
    cert = json.load(open(path))
    edges = candidate_edges(cert)
    parts = [{tuple(sorted(e)) for e in cert["layers"][0]},
             {tuple(sorted(e)) for e in cert["layers"][1]},
             {tuple(sorted(e)) for e in cert["unplaced"]}]
    sizes = [len(p) for p in parts]
    listed = [tuple(sorted(e)) for e in cert["layers"][0] + cert["layers"][1] + cert["unplaced"]]
    assert len(listed) == len(set(listed)), "an edge is listed twice"
    assert set(listed) == edges, "the certificate does not list exactly the candidate's edges"
    for layer in parts[:2]:
        assert nx.check_planarity(nx.Graph(list(layer)))[0], "a layer is not planar"
    return cert["graph"], len(edges), sizes


def main():
    rows = []
    for path in sorted(glob.glob(os.path.join(HERE, "splits", "*.json"))):
        gid, m, sizes = check(path)
        rows.append((gid, m, sizes))
        print(f"{gid}: m={m}, layers {sizes[0]} + {sizes[1]}, unplaced {sizes[2]}: OK")
    print(f"{len(rows)} certificates checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
