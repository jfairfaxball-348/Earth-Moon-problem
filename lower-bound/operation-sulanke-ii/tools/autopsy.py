"""Autopsy of the fifteen discovery-engine positive controls and Sulanke's graph.

For each union: verify the split, compute alpha, omega, an exact fractional chromatic number
(rational primal/dual certificate), extract a vertex-critical core, prove the core is not
8-colourable (DRAT), give an 8-colouring of every vertex deletion, list edge-critical edges with
8-colourings of each edge deletion, and describe the complement-component (join) structure.
Writes data/autopsy.json and certificates/<name>/.
"""
import json, sys, time
from fractions import Fraction
from pathlib import Path
import networkx as nx

sys.path.insert(0, str(Path(__file__).parent))
import emk

HERE = Path(__file__).resolve().parents[1]
SRC = emk.ROOT / "validation/lower-bound/discovery/2026-12-15-positive-controls/certificates"


def factor_critical(n, E, comp):
    G = nx.Graph(); G.add_nodes_from(comp)
    # complement edges inside comp
    Es = set(E)
    for i, a in enumerate(comp):
        for b in comp[i + 1:]:
            if (min(a, b), max(a, b)) not in Es:
                G.add_edge(a, b)
    if len(comp) % 2 == 0:
        return False, G.number_of_edges()
    for v in comp:
        H = G.copy(); H.remove_node(v)
        if len(nx.max_weight_matching(H, maxcardinality=True)) * 2 != len(comp) - 1:
            return False, G.number_of_edges()
    return True, G.number_of_edges()


def analyse(name, path_graph, path_layers=None):
    t0 = time.time()
    n, E, E1, E2 = emk.load(path_layers or path_graph)
    if path_layers:
        n2, Eg, _, _ = emk.load(path_graph)
        assert n2 == n and set(Eg) == set(E)
    split = emk.check_split(n, E, E1, E2)
    A = emk.adj_masks(n, E)
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(E)
    omega = max(len(c) for c in nx.find_cliques(G))
    al = emk.alpha(n, A)
    fc = emk.frac_certificate(n, A)
    core = emk.vertex_critical_core(n, E, 8)
    m, Ec, labels = emk.induced(n, E, core)
    Ac = emk.adj_masks(m, Ec)
    out = HERE / "certificates" / name
    dr = emk.drat_certify(m, Ec, 8, out, "core_non8")
    cr = emk.critical_report(m, Ec, 8)
    Gc = nx.Graph(); Gc.add_nodes_from(range(m)); Gc.add_edges_from(Ec)
    omega_c = max(len(c) for c in nx.find_cliques(Gc))
    al_c = emk.alpha(m, Ac)
    fcc = emk.frac_certificate(m, Ac)
    comps = emk.complement_components(m, Ac)
    compinfo = []
    for comp in comps:
        fcrit, ce = factor_critical(m, Ec, comp)
        compinfo.append({"size": len(comp), "complement_edges": ce, "factor_critical": fcrit,
                         "vertices": comp})
    nine = emk.kcolour(m, Ec, 9)
    mis = emk.maximal_independent_sets(m, Ac)
    maxsets = [s for s in mis if emk.popcount(s) == al_c]
    # layer statistics restricted to the core
    lab = {u: i for i, u in enumerate(labels)}
    L1 = [(lab[a], lab[b]) for a, b in E1 if a in lab and b in lab]
    L2 = [(lab[a], lab[b]) for a, b in E2 if a in lab and b in lab]
    degs = sorted(Gc.degree(v) for v in range(m))
    rec = {
        "name": name, "n": n, "m": len(E), "split_planar": split, "omega": omega, "alpha": al,
        "chi_f_union": [str(fc["lower"]), str(fc["upper"])],
        "core_labels": labels, "core_n": m, "core_m": len(Ec), "core_omega": omega_c,
        "core_alpha": al_c, "core_chi_f": [str(fcc["lower"]), str(fcc["upper"])],
        "core_non8_drat": dr["status"], "core_9colouring": nine,
        "core_vertex_critical": not cr["vertex_noncritical"],
        "core_edge_noncritical": cr["edge_noncritical"],
        "core_edges_critical": len(Ec) - len(cr["edge_noncritical"]),
        "complement_components": compinfo,
        "core_maximal_independent_sets": len(mis), "core_maximum_independent_sets": len(maxsets),
        "core_layer_edges": [len(L1), len(L2)], "core_degrees": degs,
        "core_euler_slack": 6 * m - 12 - len(Ec), "seconds": round(time.time() - t0, 1),
    }
    (out / "core.json").write_text(json.dumps({
        "source": name, "core_labels": labels, "n": m, "edges": Ec, "E1": L1, "E2": L2,
        "nine_colouring": nine, "vertex_deletion_8colourings": {str(k): v for k, v in cr["vertex_witness"].items()},
        "edge_deletion_8colourings": {f"{a}-{b}": v for (a, b), v in cr["edge_witness"].items()},
        "edge_noncritical": cr["edge_noncritical"],
        "chi_f_core_certificate": {"dual_weights": fcc["dual_weights"], "dual_mwis": fcc["dual_mwis"],
                                   "primal": [[list(emk.bits(S)), str(q)] for S, q in fcc["primal"].items()]},
        "drat": dr}, indent=1))
    return rec


def main():
    jobs = [("sulanke", emk.ROOT / "validation/sulanke.json", None)]
    for d in sorted(SRC.iterdir()):
        jobs.append((d.name.split("-")[0], d / "graph.json", d / "layers.json"))
    only = sys.argv[1:]
    res = []
    for name, g, l in jobs:
        if only and name not in only:
            continue
        r = analyse(name, g, l)
        print(json.dumps({k: r[k] for k in ("name", "n", "m", "alpha", "omega", "chi_f_union", "core_n",
                                             "core_m", "core_alpha", "core_omega", "core_chi_f",
                                             "core_non8_drat", "core_vertex_critical",
                                             "core_edges_critical", "core_euler_slack", "seconds")}), flush=True)
        print("   comps:", [(c["size"], c["complement_edges"], c["factor_critical"]) for c in r["complement_components"]], flush=True)
        res.append(r)
    (HERE / "data" / ("autopsy.json" if not only else "autopsy-partial.json")).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
