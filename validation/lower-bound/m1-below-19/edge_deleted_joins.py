"""For graphs F (a JSON list of edge lists), list the edges e of G = K_a v F that lie in every
K9 of G, one per orbit of Aut(G), and write each G - e as a solver input. If G has no K9,
every edge is a candidate.

usage: edge_deleted_joins.py GRAPHS_JSON OUT_DIR a"""
import json, sys, itertools, networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher
src, outdir, a = sys.argv[1], sys.argv[2], int(sys.argv[3])
Fs = json.load(open(src))
import os; os.makedirs(outdir, exist_ok=True)
for idx, E in enumerate(Fs):
    F = nx.Graph(); F.add_edges_from(map(tuple, E)); n = F.number_of_nodes()
    G = F.copy(); apex = list(range(n, n + a))
    G.add_edges_from(itertools.combinations(apex, 2)); G.add_edges_from((p, v) for p in apex for v in range(n))
    k9 = [c for c in nx.find_cliques(G) if len(c) >= 9]
    assert all(len(c) == 9 for c in k9)
    common = None
    for c in k9:
        es = {tuple(sorted(e)) for e in itertools.combinations(c, 2)}
        common = es if common is None else common & es
    common = sorted(common or [tuple(sorted(e)) for e in G.edges()])
    # orbit representatives under Aut(G)
    autos = list(GraphMatcher(G, G).isomorphisms_iter()) if len(common) > 1 else [dict((v, v) for v in G)]
    reps, seen = [], set()
    for e in common:
        if e in seen: continue
        reps.append(e)
        for m in autos:
            seen.add(tuple(sorted((m[e[0]], m[e[1]]))))
    print(f"F#{idx}: e(F)={F.number_of_edges()} G n={G.number_of_nodes()} m={G.number_of_edges()} K9s={len(k9)} "
          f"edges in every K9={len(common)} orbit reps={reps} |Aut(G)|={len(autos)}")
    for r in reps:
        H = G.copy(); H.remove_edge(*r)
        assert not any(len(c) >= 9 for c in nx.find_cliques(H))
        json.dump({"num_vertices": H.number_of_nodes(), "edges": sorted(map(sorted, H.edges()))},
                  open(f"{outdir}/F{idx}-K{a}-minus-{r[0]}-{r[1]}.json", "w"))
