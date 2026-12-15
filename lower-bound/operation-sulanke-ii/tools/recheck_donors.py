"""Re-examine the chi_f = 8 records of the donor scan with support-restricted certificates.

Reads the scan log lines (JSON per record), reloads each record with lower bound 8 from its path,
recomputes exact chi_f with emk.frac_certificate, enumerates tight sets on the support and tests
1_supp against their GF(p) span for p = 2, 3, 5, 7.  Writes data/donor_recheck.json.
"""
import json, sys
from fractions import Fraction
from pathlib import Path
import networkx as nx
sys.path.insert(0, str(Path(__file__).parent))
import emk, tight
from scan_donors import records

OUT = Path(__file__).resolve().parents[1] / "data" / "donor_recheck.json"


def find(path, h):
    d = json.loads((emk.ROOT / path).read_text(encoding="utf-8-sig"))
    for r1, r2 in records(d, path):
        E1 = emk.norm(r1); E2 = [e for e in emk.norm(r2) if e not in set(emk.norm(r1))]
        E = sorted(set(E1) | set(E2)); n = 1 + max(max(e) for e in E)
        G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(E)
        if nx.weisfeiler_lehman_graph_hash(G, iterations=4) == h:
            return n, E, E1, E2
    raise KeyError(h)


def main(log, maxn=70):
    rows = []
    for line in open(log):
        if not line.startswith("{"):
            continue
        r = json.loads(line)
        if Fraction(r["chi_f"][0]) > 8 or r["n"] > maxn:
            continue
        n, E, E1, E2 = find(r["path"], r["hash"])
        A = emk.adj_masks(n, E)
        fc = emk.frac_certificate(n, A)
        row = {"path": r["path"], "n": n, "m": len(E), "chi_f": [str(fc["lower"]), str(fc["upper"])],
               "alpha": emk.alpha(n, A), "omega": len(emk.greedy_clique(n, A))}
        w = fc["dual_weights"]; cap = fc["dual_mwis"]
        supp = [v for v in range(n) if w[v] > 0]
        row.update(W=sum(w), A=cap, support=len(supp), weights=sorted(set(w)))
        if sum(w) == 8 * cap:
            T = tight.tight_sets(n, A, w, cap)
            sm = sum(1 << v for v in supp)
            row["tight_sets"] = len(T)
            for p in (2, 3, 5, 7):
                g = tight.gf_span_certificate(n, T, sm, p)
                row[f"gf{p}"] = None if g is None else [i for i in range(n) if g[i]]
        print(json.dumps(row), flush=True)
        rows.append(row)
    OUT.write_text(json.dumps(rows, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
