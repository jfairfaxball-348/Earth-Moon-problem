"""Scan tracked two-layer JSON records for nine-chromatic biplanar graphs with chi_f <= 8.

Own lightweight harvest (does not use the discovery engine). For each record with explicit layers
E1/E2 or edges_part1/edges_part2: check both layers planar, dedupe by WL hash, test 8-colourability
by SAT (UNSAT here is unproved and only selects candidates), then compute exact chi_f bounds and
GF(p) tight-set certificates for those with chi_f <= 8.
Output: data/donor_scan.json
"""
import json, subprocess, sys, time
from pathlib import Path
import networkx as nx
sys.path.insert(0, str(Path(__file__).parent))
import emk, tight

ROOT = emk.ROOT
OUT = Path(__file__).resolve().parents[1] / "data" / "donor_scan.json"


def records(obj, path, depth=0):
    if depth > 4:
        return
    if isinstance(obj, dict):
        for a, b in (("edges_part1", "edges_part2"), ("E1", "E2")):
            if a in obj and b in obj and isinstance(obj[a], list) and isinstance(obj[b], list):
                yield obj[a], obj[b]
        for v in obj.values():
            if isinstance(v, (dict, list)):
                yield from records(v, path, depth + 1)
    elif isinstance(obj, list) and len(obj) < 2000:
        for v in obj:
            if isinstance(v, (dict, list)):
                yield from records(v, path, depth + 1)


def main(maxn=120):
    files = subprocess.run(["git", "ls-files", "*.json"], cwd=ROOT, capture_output=True, text=True).stdout.split()
    seen = {}
    t0 = time.time()
    for f in files:
        p = ROOT / f
        try:
            if p.stat().st_size > 3_000_000:
                continue
            d = json.loads(p.read_text(encoding="utf-8-sig"))
        except Exception:
            continue
        for r1, r2 in records(d, f):
            try:
                E1 = emk.norm(r1); E2 = emk.norm(r2)
            except Exception:
                continue
            if not E1 or not E2:
                continue
            E = tuple(sorted(set(E1) | set(E2)))
            n = 1 + max(max(e) for e in E)
            if n > maxn or n < 9:
                continue
            G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(E)
            h = nx.weisfeiler_lehman_graph_hash(G, iterations=4)
            if h in seen:
                seen[h]["paths"].append(f)
                continue
            seen[h] = {"paths": [f], "n": n, "m": len(E)}
            if len(E) > 6 * n - 12 or not (emk.is_planar(n, E1) and emk.is_planar(n, [e for e in E2 if e not in set(E1)])):
                seen[h]["status"] = "not_split"
                continue
            c8 = emk.kcolour(n, list(E), 8)
            if c8 is not None:
                seen[h]["status"] = "8col"
                continue
            seen[h]["status"] = "non8_unproved"
            seen[h]["E1"] = E1; seen[h]["E2"] = [e for e in E2 if e not in set(E1)]
    cands = {h: r for h, r in seen.items() if r.get("status") == "non8_unproved"}
    print("records", len(seen), "non8 candidates", len(cands), round(time.time() - t0), "s", flush=True)
    res = []
    for h, r in sorted(cands.items(), key=lambda x: x[1]["n"]):
        n = r["n"]; E = sorted(set(r["E1"]) | set(r["E2"]))
        A = emk.adj_masks(n, E)
        try:
            fc = emk.frac_certificate(n, A)
        except Exception as ex:
            print("frac failed", r["paths"][0], ex); continue
        row = {"hash": h, "n": n, "m": len(E), "path": r["paths"][0], "copies": len(r["paths"]),
               "chi_f": [str(fc["lower"]), str(fc["upper"])]}
        if fc["upper"] <= 8:
            w = fc["dual_weights"]; cap = fc["dual_mwis"]
            try:
                T = tight.tight_sets(n, A, w, cap)
                row["tight_sets"] = len(T)
                # tight_sets() enumerates the support only, so the target is 1_supp and a
                # certificate proves chi(G[supp]) > 8 (hence chi(G) > 8).  Using 1_V here would
                # let a weight-0 vertex masquerade as a certificate.
                supp = sum(1 << v for v in range(n) if w[v] > 0)
                row["support"] = bin(supp).count("1")
                for pr in (2, 3, 5):
                    g = tight.gf_span_certificate(n, T, supp, pr)
                    row[f"gf{pr}"] = None if g is None else [i for i in range(n) if g[i]]
            except RuntimeError as ex:
                row["tight_sets"] = str(ex)
        print(json.dumps(row), flush=True)
        res.append(row)
    OUT.write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
