"""Exact check of a hard-control graph: two planar layers, chi = 9 and chi_f <= 8.

    python verify_hc.py FILE [--drat-trim PATH]

FILE is a frac_anneal output (first line "n m best", then "layer u v") or a JSON file with
"n", "edges_part1", "edges_part2". Prints a JSON verdict.
"""
import itertools, json, subprocess, sys, tempfile
from fractions import Fraction
from pathlib import Path
import networkx as nx
from scipy.optimize import linprog
import ctypes, shutil
from pysat.solvers import Cadical153, Glucose4


def read(path):
    text = Path(path).read_text()
    if text.lstrip().startswith("{"):
        d = json.loads(text)
        return d["n"], [[tuple(e) for e in d["edges_part1"]], [tuple(e) for e in d["edges_part2"]]]
    lines = text.split("\n")
    n = int(lines[0].split()[0])
    layers = [[], []]
    for line in lines[1:]:
        if line.strip():
            l, u, v = map(int, line.split())
            layers[l].append((u, v))
    return n, layers


def colouring_cnf(n, edges, k):
    var = lambda v, c: v * k + c + 1
    cnf = [[var(v, c) for c in range(k)] for v in range(n)]
    cnf += [[-var(u, c), -var(v, c)] for u, v in edges for c in range(k)]
    return cnf, var


def main():
    path = sys.argv[1]
    drat = sys.argv[sys.argv.index("--drat-trim") + 1] if "--drat-trim" in sys.argv else None
    n, layers = read(path)
    out = {"file": str(path), "n": n}
    union = set()
    for i, layer in enumerate(layers):
        H = nx.Graph(); H.add_nodes_from(range(n)); H.add_edges_from(layer)
        out[f"layer{i}_edges"], out[f"layer{i}_planar"] = H.number_of_edges(), nx.check_planarity(H)[0]
        union |= {tuple(sorted(e)) for e in layer}
    assert all(u != v for u, v in union)
    edges = sorted(union)
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(edges)
    out["edges"] = len(edges)
    out["omega"] = max(len(c) for c in nx.find_cliques(G))
    # chromatic number: 9-colouring and no 8-colouring (with a DRAT proof)
    for k in (9, 8):
        cnf, var = colouring_cnf(n, edges, k)
        # symmetry: put the vertices of one maximum clique in fixed colours
        clique = max(nx.find_cliques(G), key=len)
        cnf += [[var(v, i)] for i, v in enumerate(clique[:k])]
        with Glucose4(bootstrap_with=cnf, with_proof=True) as s:
            sat = s.solve()
            out[f"{k}_colourable"] = sat
            if sat:
                model = set(x for x in s.get_model() if x > 0)
                col = [next(c for c in range(k) if var(v, c) in model) for v in range(n)]
                assert all(col[u] != col[v] for u, v in edges)
            elif drat:
                ctypes.CDLL(None).fflush(None)  # the Glucose trace must be on disk
                with tempfile.TemporaryDirectory() as w:
                    cnfp, prf = Path(w) / "f.cnf", Path(w) / "f.drat"
                    cnfp.write_text(f"p cnf {n * k} {len(cnf)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cnf))
                    s.prfile.seek(0)
                    with prf.open("wb") as handle:
                        shutil.copyfileobj(s.prfile, handle)
                        if handle.tell() == 0:
                            handle.write(b"0\n")
                    res = subprocess.run([drat, str(cnfp), str(prf)], capture_output=True, text=True)
                    out["non8_drat"] = "s VERIFIED" in res.stdout
    # fractional chromatic number at most 8, exactly
    sets = [frozenset(c) for c in nx.find_cliques(nx.complement(G))]
    A = [[-(1 if v in s else 0) for s in sets] for v in range(n)]
    res = linprog([1] * len(sets), A_ub=A, b_ub=[-1] * n, bounds=(0, None), method="highs-ds")
    out["chi_f_float"] = round(res.fun, 9)
    x = [Fraction(v).limit_denominator(10000) for v in res.x]
    cover_ok = all(sum(x[j] for j, s in enumerate(sets) if v in s) >= 1 for v in range(n))
    out["chi_f_upper_exact"] = str(sum(x)) if cover_ok else None
    out["chi_f_at_most_8"] = cover_ok and sum(x) <= 8
    dual = linprog([-1] * n, A_ub=[[1 if v in s else 0 for v in range(n)] for s in sets], b_ub=[1] * len(sets),
                   bounds=(0, None), method="highs-ds")
    w = [Fraction(v).limit_denominator(10000) for v in dual.x]
    clique_ok = all(sum(w[v] for v in s) <= 1 for s in sets)
    out["chi_f_lower_exact"] = str(sum(w)) if clique_ok else None
    if "--core" in sys.argv:
        out.update(check_core(G, json.loads(Path(path).read_text())["critical_core"]))
    print(json.dumps(out))


def colourable(H, k):
    nodes = list(H)
    index = {v: i for i, v in enumerate(nodes)}
    var = lambda v, c: index[v] * k + c + 1
    cnf = [[var(v, c) for c in range(k)] for v in nodes]
    cnf += [[-var(u, c), -var(v, c)] for u, v in H.edges() for c in range(k)]
    with Cadical153(bootstrap_with=cnf) as s:
        return s.solve()


def fractional(H):
    nodes = list(H)
    sets = [frozenset(c) for c in nx.find_cliques(nx.complement(H))]
    res = linprog([1] * len(sets), A_ub=[[-(1 if v in s else 0) for s in sets] for v in nodes],
                  b_ub=[-1] * len(nodes), bounds=(0, None), method="highs")
    return round(res.fun, 9)


def check_core(G, core):
    """The listed core is 9-critical, has two universal vertices, and the rest R has chi 7, chi_f 6."""
    C = G.subgraph(core).copy()
    critical = not colourable(C, 8) and all(colourable(nx.restricted_view(C, [], [e]), 8) for e in C.edges())
    apices = [v for v in C if C.degree(v) == len(C) - 1]
    R = C.subgraph([v for v in C if v not in apices]).copy()
    return {"core_vertices": len(C), "core_edges": C.number_of_edges(), "core_9_critical": critical,
            "core_universal": len(apices), "rest_vertices": len(R), "rest_edges": R.number_of_edges(),
            "rest_7_colourable": colourable(R, 7), "rest_6_colourable": colourable(R, 6),
            "rest_chi_f_float": fractional(R), "rest_omega": max(map(len, nx.find_cliques(R)))}


main()
