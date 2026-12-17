"""Route C of lower-bound/PROOF_MAP.md: is a graph planar plus a linear forest?

A graph C is in route C's class when its edges split into a planar graph P and a
graph L contained in a Hamiltonian cycle on V(C), that is, a linear forest or a
Hamiltonian cycle. Then C + K2 is biplanar, so chi_2 >= chi(C) + 2.

decide(G) answers exactly by lazy SAT (PySAT, Glucose4):
  x_e true means edge e goes to L, false means it goes to P.
  - every vertex has at most two L-edges (cardinality constraint);
  - L has at least m - (3n - 6) edges (P is planar);
  - lazily, L contains no cycle shorter than n (cycle cut);
  - lazily, P contains no Kuratowski subdivision (some edge of it goes to L).
Every cut holds for every valid split, so "False" means no split exists, given a
correct SAT solver. "True" splits are re-checked here without the solver.

Run with the repository venv:  .venv/Scripts/python.exe validation/lower-bound/route-c/planar_plus_linear_forest.py
"""
import itertools
import networkx as nx
from pysat.solvers import Glucose4
from pysat.card import CardEnc, EncType


def decide(G, max_iter=200000):
    edges = [tuple(sorted(e)) for e in G.edges()]
    idx = {e: i + 1 for i, e in enumerate(edges)}
    top = len(edges)
    n, m = G.number_of_nodes(), G.number_of_edges()
    s = Glucose4()

    def add(enc):
        nonlocal top
        top = max(top, enc.nv)
        for c in enc.clauses:
            s.add_clause(c)

    for v in G.nodes():
        lits = [idx[tuple(sorted((v, w)))] for w in G[v]]
        if len(lits) > 2:
            add(CardEnc.atmost(lits, bound=2, top_id=top, encoding=EncType.seqcounter))
    need = m - (3 * n - 6)
    if need > n:
        return False, None
    if need > 0:
        add(CardEnc.atleast(list(range(1, m + 1)), bound=need, top_id=top, encoding=EncType.seqcounter))
    for _ in range(max_iter):
        if not s.solve():
            return False, None
        model = set(l for l in s.get_model() if l > 0)
        L = [e for e in edges if idx[e] in model]
        P = [e for e in edges if idx[e] not in model]
        bad = False
        try:
            cyc = [tuple(sorted(e[:2])) for e in nx.find_cycle(nx.Graph(L))]
            if len(cyc) < n:
                s.add_clause([-idx[e] for e in cyc])
                bad = True
        except nx.NetworkXNoCycle:
            pass
        GP = nx.Graph()
        GP.add_nodes_from(G.nodes())
        GP.add_edges_from(P)
        ok, cert = nx.check_planarity(GP, counterexample=True)
        if not ok:
            s.add_clause([idx[tuple(sorted(e))] for e in cert.edges()])
            bad = True
        if not bad:
            return True, L
    raise RuntimeError("iteration cap reached")


def check_split(G, L):
    """Independent check of a positive answer: L is a linear forest or a
    Hamiltonian cycle of G, and G - L is planar."""
    GL = nx.Graph(L)
    assert all(G.has_edge(*e) for e in L)
    assert all(d <= 2 for _, d in GL.degree())
    cycles = nx.cycle_basis(GL)
    assert not cycles or (len(cycles) == 1 and len(cycles[0]) == G.number_of_nodes())
    GP = G.copy()
    GP.remove_edges_from(L)
    assert nx.check_planarity(GP)[0]


def hajos(k):
    """Hajos join of two copies of K_k: delete one edge at the shared vertex in each, add an edge between the far ends."""
    G = nx.Graph()
    G.add_edges_from(itertools.combinations(range(k), 2))
    G.add_edges_from(itertools.combinations([0] + list(range(k, 2 * k - 1)), 2))
    G.remove_edge(0, 1)
    G.remove_edge(0, k)
    G.add_edge(1, k)
    return G


def join(G, a):
    """G joined with K_a."""
    H = nx.convert_node_labels_to_integers(G)
    n = H.number_of_nodes()
    for i in range(a):
        H.add_edges_from((n + i, v) for v in range(n + i))
    return H


if __name__ == "__main__":
    k7e = nx.complete_graph(7)
    k7e.remove_edge(0, 1)
    cases = [
        ("K6", nx.complete_graph(6), 6),
        ("K7 - e", k7e, 6),
        ("Hajos(K6,K6)", hajos(6), 6),
        ("K7", nx.complete_graph(7), 7),
        ("Hajos(K7,K7)", hajos(7), 7),
        ("K2 + Hajos(K5,K5)", join(hajos(5), 2), 7),
        ("K1 + Hajos(K6,K6)", join(hajos(6), 1), 7),
    ]
    # The 7-critical graphs found in the M1 windows (validation/lower-bound/m1-below-19).
    import glob, json, os
    m1 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "m1-below-19")
    for i, E in enumerate(json.load(open(os.path.join(m1, "window-7-critical-13", "window-graphs.json")))):
        cases.append((f"window 13, F{i}", nx.Graph([tuple(e) for e in E]), 7))
    for d in sorted(glob.glob(os.path.join(m1, "window-7-critical-14", "K3-join-F*-minus-K3-edge"))):
        g = json.load(open(os.path.join(d, "graph.json")))
        n = g["num_vertices"]
        J = nx.Graph([tuple(e) for e in g["edges"]])
        F = J.subgraph(range(n - 3)).copy()
        assert all(J.has_edge(a, v) for a in range(n - 3, n) for v in F)
        cases.append((f"window 14, {os.path.basename(d)[8:10]}", F, 7))
    for name, G, chi in cases:
        r, L = decide(G)
        if r:
            check_split(G, L)
        print(f"{name:20s} n={G.number_of_nodes():2d} m={G.number_of_edges():2d} chi={chi}  "
              f"planar + linear forest: {'yes, split checked' if r else 'no'}", flush=True)
