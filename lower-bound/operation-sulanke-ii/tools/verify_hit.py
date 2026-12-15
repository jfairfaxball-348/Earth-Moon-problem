"""Independent verification of a parity-annealer hit.

1. layers disjoint and planar (networkx);
2. weights: exact maximum-weight independent set (emk B&B) equals A, W = k*A;
3. parity: every tight independent set (enumerated by tight.tight_sets) meets S evenly, |S| odd;
4. DRAT proof that the union is not k-colourable (CaDiCaL + drat-trim), and a (k+1)-colouring;
5. exact chi_f with rational certificate; vertex-critical core with criticality witnesses;
   core chi_f and complement components; GF(2) certificate on the core.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import emk, tight


def verify(path, outdir=None, core=True):
    d = json.loads(Path(path).read_text())
    n = d["n"]; w = d["weights"]; A_ = d["A"]; S = d["S"]
    E1 = emk.norm(d["E1"]); E2 = emk.norm(d["E2"])
    E = sorted(set(E1) | set(E2))
    rep = {"file": str(path), "n": n, "m": len(E)}
    rep["split_planar"] = emk.check_split(n, E, E1, E2)
    A = emk.adj_masks(n, E)
    mw, _ = emk.max_weight_independent(n, A, w)
    W = sum(w); k = W // A_
    rep.update({"W": W, "A": A_, "mwis": mw, "k": k, "boundary": mw == A_ and W == k * A_})
    T = tight.tight_sets(n, A, w, A_)
    Smask = sum(1 << v for v in S)
    odd = [t for t in T if emk.popcount(t & Smask) % 2]
    rep["tight_sets"] = len(T); rep["odd_tight"] = len(odd); rep["S_odd"] = len(S) % 2 == 1
    rep["parity_certificate_valid"] = rep["boundary"] and not odd and rep["S_odd"]
    od = Path(outdir) if outdir else Path(path).with_suffix("")
    dr = emk.drat_certify(n, E, k, od, f"non{k}")
    rep["drat"] = dr["status"]
    col = emk.kcolour(n, E, k + 1)
    rep["colouring_k+1"] = col
    fc = emk.frac_certificate(n, A)
    rep["chi_f"] = [str(fc["lower"]), str(fc["upper"])]
    G = {"alpha": emk.alpha(n, A)}
    rep.update(G)
    if core:
        cv = emk.vertex_critical_core(n, E, k)
        m, Ec, lab = emk.induced(n, E, cv)
        Ac = emk.adj_masks(m, Ec)
        cr = emk.critical_report(m, Ec, k)
        drc = emk.drat_certify(m, Ec, k, od, f"core_non{k}")
        fcc = emk.frac_certificate(m, Ac)
        comps = emk.complement_components(m, Ac)
        wc = fcc["dual_weights"]; capc = fcc["dual_mwis"]
        try:
            Tc = tight.tight_sets(m, Ac, wc, capc)
            g = tight.gf_span_certificate(m, Tc, (1 << m) - 1, 2) if fcc["upper"] == k else None
        except RuntimeError:
            Tc = []; g = None
        import networkx as nx
        Gc = nx.Graph(); Gc.add_nodes_from(range(m)); Gc.add_edges_from(Ec)
        rep["core"] = {"labels": lab, "n": m, "m": len(Ec), "drat": drc["status"],
                       "vertex_critical": not cr["vertex_noncritical"],
                       "edges_critical": len(Ec) - len(cr["edge_noncritical"]),
                       "chi_f": [str(fcc["lower"]), str(fcc["upper"])],
                       "alpha": emk.alpha(m, Ac), "omega": max(len(c) for c in nx.find_cliques(Gc)),
                       "complement_component_sizes": sorted(len(c) for c in comps),
                       "connectivity": nx.node_connectivity(Gc),
                       "gf2_certificate": None if g is None else [lab[i] for i in range(m) if g[i]],
                       "core_dual_weights": wc, "core_dual_cap": capc}
        (od / "core.json").write_text(json.dumps({"labels": lab, "edges": Ec,
            "vertex_deletion_colourings": {str(a): b for a, b in cr["vertex_witness"].items()},
            "edge_deletion_colourings": {f"{a}-{b}": c for (a, b), c in cr["edge_witness"].items()},
            "chi_f_certificate": {"dual_weights": wc, "dual_mwis": capc,
                                  "primal": [[list(emk.bits(Sx)), str(q)] for Sx, q in fcc["primal"].items()]}}))
    (od / "report.json").write_text(json.dumps(rep, indent=1))
    return rep


if __name__ == "__main__":
    for p in sys.argv[1:]:
        r = verify(p)
        print(json.dumps({k: v for k, v in r.items() if k != "colouring_k+1"}, indent=1))
