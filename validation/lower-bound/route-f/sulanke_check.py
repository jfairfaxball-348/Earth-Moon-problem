"""Which graphs in a bundle contain Sulanke's K6 v C5 as a subgraph (not necessarily induced)?
usage: sulanke_check.py BUNDLE.jsonl [ID ...]"""
import json, sys
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher

S = nx.complete_graph(6)
for i in range(5):
    S.add_edge(6 + i, 6 + (i + 1) % 5)
for a in range(6):
    for b in range(6, 11):
        S.add_edge(a, b)
want = set(sys.argv[2:])
for line in open(sys.argv[1]):
    r = json.loads(line)
    if want and r["id"] not in want:
        continue
    G = nx.Graph()
    G.add_nodes_from(range(r["n"]))
    for L in r["layers"]:
        G.add_edges_from(map(tuple, L))
    found = next(GraphMatcher(G, S).subgraph_monomorphisms_iter(), None) is not None
    print(json.dumps({"graph": r["id"], "contains_K6vC5": found}), flush=True)
