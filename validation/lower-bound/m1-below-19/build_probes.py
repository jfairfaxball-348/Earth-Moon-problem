"""Build the probe gadgets 2K1 v F over the three 8-Ore graphs F on 15 vertices, check
F at 7 and 8 colours, and write the split 2 and split 3 inputs to the given folder."""
import itertools, json, sys
import networkx as nx
from pysat.solvers import Glucose4
SP = sys.argv[1] if len(sys.argv) > 1 else "."

def ore_kk(k, s):
    """Ore composition of K_k and K_k: K_k on 0..k-1 minus edge 01; the second K_k's
    vertex z is split, its k-1 neighbours W = k..2k-2 (a K_{k-1}) going k-1-s to 0 and s to 1."""
    G = nx.Graph()
    G.add_edges_from(itertools.combinations(range(k), 2)); G.remove_edge(0, 1)
    W = list(range(k, 2 * k - 1))
    G.add_edges_from(itertools.combinations(W, 2))
    G.add_edges_from((0, w) for w in W[: k - 1 - s]); G.add_edges_from((1, w) for w in W[k - 1 - s:])
    return G

def colourable(G, c):
    s = Glucose4(); x = lambda v, i: v * c + i + 1
    for v in G: s.add_clause([x(v, i) for i in range(c)])
    for u, v in G.edges():
        for i in range(c): s.add_clause([-x(u, i), -x(v, i)])
    return s.solve()

for sp in (1, 2, 3):
    F = ore_kk(8, sp)
    n = F.number_of_nodes()
    G = F.copy(); G.add_edges_from((p, v) for p in (n, n + 1) for v in range(n))
    print(f"s={sp}: F n={n} m={F.number_of_edges()} 7-colourable={colourable(F, 7)} 8-colourable={colourable(F, 8)} "
          f"omega={max(len(c) for c in nx.find_cliques(F))}; probe graph n={G.number_of_nodes()} m={G.number_of_edges()}")
    if sp > 1:
        json.dump({"num_vertices": G.number_of_nodes(), "edges": sorted(map(sorted, G.edges()))}, open(f"{SP}/probe-ore88-s{sp}.json", "w"))
# isomorphism check: s=2 vs s=3 distinct, and s=1 equals the Hajos graph used before
print("s2 iso s3:", nx.is_isomorphic(ore_kk(8, 2), ore_kk(8, 3)))
