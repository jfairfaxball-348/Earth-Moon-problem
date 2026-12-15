#!/usr/bin/env python3
"""Independent replay of every certificate in ../certificates.

Deliberately does not import emk.py or any repository solver. Needs Python 3, networkx (planarity
only) and, for the DRAT part, a drat-trim binary (path via --drat-trim; default: the repository's
native build if present). Every check is exact; any failure raises.

For each certificate directory it checks:
  * the two layers are disjoint, simple, planar and union to the stated edge set;
  * the stored CNF is exactly the k-colouring encoding of that graph (var(v,c) = v*k+c+1) plus unit
    clauses fixing distinct colours on a clique (sound by colour symmetry);
  * drat-trim verifies the stored proof against that CNF;
  * every stored colouring (9-colouring, 8-colourings of G-v and G-e) is proper;
  * fractional certificates: primal sets are independent and cover every vertex; dual weights have
    exact maximum independent weight equal to the stated capacity (own branch and bound);
  * parity certificates (graph.json with weights/A/S): W = kA, max independent weight = A, and every
    tight independent set meets S evenly, which proves chi >= k+1 with no SAT call (Theorem P).
"""
import argparse
import gzip
import json
import subprocess
import sys
import tempfile
from fractions import Fraction
from itertools import combinations
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
CERT = HERE.parent / "certificates"
DEFAULT_DRAT = HERE.parents[2] / "artifacts" / "tmp" / "native" / "bin" / "drat-trim"


def norm(e):
    a, b = int(e[0]), int(e[1])
    assert a != b, "loop"
    return (a, b) if a < b else (b, a)


def masks(n, edges):
    A = [0] * n
    for a, b in edges:
        A[a] |= 1 << b
        A[b] |= 1 << a
    return A


def check_layers(n, E1, E2, edges=None):
    S1, S2 = {norm(e) for e in E1}, {norm(e) for e in E2}
    assert len(S1) == len(E1) and len(S2) == len(E2), "repeated edge in a layer"
    assert not (S1 & S2), "layers not disjoint"
    U = S1 | S2
    assert all(0 <= a < b < n for a, b in U), "vertex out of range"
    if edges is not None:
        assert U == {norm(e) for e in edges}, "layers do not union to the edge set"
    for S in (S1, S2):
        G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(S)
        assert nx.check_planarity(G)[0], "layer not planar"
    assert len(U) <= 6 * n - 12
    return sorted(U), len(S1), len(S2)


def proper(n, edges, col, k, missing_vertex=None, missing_edge=None):
    assert len(col) == n
    for v, c in enumerate(col):
        if v != missing_vertex:
            assert 0 <= c < k, ("colour out of range", v, c)
    for a, b in edges:
        if missing_vertex in (a, b) or (missing_edge is not None and norm(missing_edge) == (a, b)):
            continue
        assert col[a] != col[b], ("monochromatic edge", a, b)


def read_cnf(path):
    op = gzip.open if str(path).endswith(".gz") else open
    nv = None; cls = []
    with op(path, "rt") as f:
        cur = []
        for line in f:
            if line.startswith("c"):
                continue
            if line.startswith("p"):
                nv = int(line.split()[2]); continue
            for t in line.split():
                x = int(t)
                if x == 0:
                    cls.append(tuple(cur)); cur = []
                else:
                    cur.append(x)
    return nv, cls


def check_cnf(path, n, edges, k):
    nv, cls = read_cnf(path)
    assert nv == n * k
    A = masks(n, edges)
    expected = [tuple(v * k + c + 1 for c in range(k)) for v in range(n)]
    for u, v in edges:
        for c in range(k):
            expected.append((-(u * k + c + 1), -(v * k + c + 1)))
    units = [c for c in cls if len(c) == 1]
    rest = sorted(sorted(c) for c in cls if len(c) != 1)
    assert rest == sorted(sorted(c) for c in expected), "CNF is not the colouring encoding"
    anchor = {}
    for (lit,) in units:
        assert lit > 0
        v, c = divmod(lit - 1, k)
        assert v not in anchor and c not in anchor.values(), "anchor not injective"
        anchor[v] = c
    for a, b in combinations(anchor, 2):
        assert A[a] >> b & 1, "anchor is not a clique"
    return len(anchor)


def run_drat(drat, cnf, proof):
    with tempfile.TemporaryDirectory() as td:
        p = Path(proof)
        if p.suffix == ".gz":
            q = Path(td) / "proof.drat"
            q.write_bytes(gzip.decompress(p.read_bytes())); p = q
        r = subprocess.run([str(drat), str(cnf), str(p)], capture_output=True, text=True, timeout=3600)
        return "s VERIFIED" in r.stdout


def mwis(n, A, w):
    """Exact maximum weight of an independent set (branch and bound on bitmasks)."""
    best = [0]
    full = (1 << n) - 1

    def wsum(m):
        s = 0
        while m:
            b = m & -m; s += w[b.bit_length() - 1]; m ^= b
        return s

    def rec(cand, cur):
        if cur + wsum(cand) <= best[0]:
            return
        if not cand:
            best[0] = cur; return
        # branch on the candidate of largest degree inside cand
        v = max((i for i in range(n) if cand >> i & 1), key=lambda i: bin(A[i] & cand).count("1"))
        rec(cand & ~(1 << v) & ~A[v], cur + w[v])
        rec(cand & ~(1 << v), cur)

    rec(full, 0)
    return best[0]


def weight_exact_sets(n, A, w, target):
    """All independent sets of weight exactly target (weights positive)."""
    out = []

    def rec(start, cand, cur, members):
        if cur == target:
            out.append(members); return
        for v in range(start, n):
            if cand >> v & 1 and cur + w[v] <= target:
                rec(v + 1, cand & ~A[v], cur + w[v], members | (1 << v))

    rec(0, (1 << n) - 1, 0, 0)
    return out


def check_fractional(n, edges, cert):
    A = masks(n, edges)
    w = [int(x) for x in cert["dual_weights"]]
    cap = int(cert["dual_mwis"])
    assert mwis(n, A, w) == cap, "dual capacity wrong"
    lower = Fraction(sum(w), cap)
    cov = [Fraction(0)] * n; upper = Fraction(0)
    for S, x in cert["primal"]:
        x = Fraction(x); assert x > 0
        for a, b in combinations(S, 2):
            assert not (A[a] >> b & 1), "primal set not independent"
        for v in S:
            cov[v] += x
        upper += x
    assert all(c >= 1 for c in cov), "primal does not cover"
    return lower, upper


def check_parity(g):
    n = g["n"]; w = [int(x) for x in g["weights"]]; cap = int(g["A"]); S = set(g["S"])
    edges, _, _ = check_layers(n, g["E1"], g["E2"])
    A = masks(n, edges)
    W = sum(w); assert W % cap == 0; k = W // cap
    assert mwis(n, A, w) == cap
    tight = weight_exact_sets(n, A, w, cap)
    Smask = sum(1 << v for v in S)
    assert len(S) % 2 == 1
    odd = [t for t in tight if bin(t & Smask).count("1") % 2]
    assert not odd, "a tight set meets S oddly"
    for p in g.get("protected_nonedges", []):
        assert norm(p) not in set(edges)
    return k, len(tight)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--drat-trim", default=str(DEFAULT_DRAT))
    ap.add_argument("--skip-drat", action="store_true")
    ap.add_argument("only", nargs="*")
    args = ap.parse_args()
    drat = Path(args.drat_trim)
    use_drat = not args.skip_drat and drat.exists()
    rows = []
    for d in sorted(CERT.iterdir()):
        if args.only and d.name not in args.only:
            continue
        row = {"name": d.name}
        if (d / "graph.json").exists():
            g = json.loads((d / "graph.json").read_text())
            n = g["n"]; edges, m1, m2 = check_layers(n, g["E1"], g["E2"])
            row.update(n=n, m=len(edges), pages=[m1, m2])
            if "weights" in g:
                k, nt = check_parity(g)
                row["parity"] = f"chi > {k} (Theorem P, {nt} tight sets, all even on S)"
            if g.get("nine_colouring"):
                proper(n, edges, g["nine_colouring"], 9); row["nine_colouring"] = True
            rep = d / "report.json"
            if rep.exists() and json.loads(rep.read_text()).get("colouring_k+1"):
                proper(n, edges, json.loads(rep.read_text())["colouring_k+1"], 9)
                row["nine_colouring"] = True
            cnf = d / "non8.cnf"
            if cnf.exists():
                row["anchor"] = check_cnf(cnf, n, edges, 8)
                prf = next(d.glob("non8.drat*"))
                row["non8_drat"] = (run_drat(drat, cnf, prf) and "VERIFIED") if use_drat else "SKIPPED"
                assert row["non8_drat"] in ("VERIFIED", "SKIPPED"), row
        if (d / "core.json").exists():
            c = json.loads((d / "core.json").read_text())
            if "edges" in c and "E1" in c:
                n = c["n"]; edges, m1, m2 = check_layers(n, c["E1"], c["E2"], c["edges"])
            else:  # parity-hit core stored on graph.json labels
                g = json.loads((d / "graph.json").read_text())
                lab = c["labels"]; idx = {v: i for i, v in enumerate(lab)}
                n = len(lab)
                sub = lambda E: [(idx[a], idx[b]) for a, b in E if a in idx and b in idx]
                edges, m1, m2 = check_layers(n, sub(g["E1"]), sub(g["E2"]), c["edges"])
            row.update(core_n=n, core_m=len(edges))
            if c.get("nine_colouring"):
                proper(n, edges, c["nine_colouring"], 9); row["core_nine_colouring"] = True
            vd = c.get("vertex_deletion_8colourings") or c.get("vertex_deletion_colourings") or {}
            for v, col in vd.items():
                proper(n, edges, col, 8, missing_vertex=int(v))
            ed = c.get("edge_deletion_8colourings") or c.get("edge_deletion_colourings") or {}
            for e, col in ed.items():
                a, b = map(int, e.replace("(", "").replace(")", "").replace("-", ",").split(","))
                proper(n, edges, col, 8, missing_edge=(a, b))
            row["vertex_critical"] = len(vd) == n
            row["critical_edges"] = len(ed)
            cf = c.get("chi_f_core_certificate") or c.get("chi_f_certificate")
            if cf:
                lo, up = check_fractional(n, edges, cf)
                row["chi_f"] = str(lo) if lo == up else f"[{lo}, {up}]"
            cnf = d / "core_non8.cnf"
            if cnf.exists():
                row["core_anchor"] = check_cnf(cnf, n, edges, 8)
                prf = next(d.glob("core_non8.drat*"))
                row["core_non8_drat"] = (run_drat(drat, cnf, prf) and "VERIFIED") if use_drat else "SKIPPED"
                assert row["core_non8_drat"] in ("VERIFIED", "SKIPPED"), row
        rows.append(row)
        print(json.dumps(row), flush=True)
    print(f"ALL {len(rows)} CERTIFICATE DIRECTORIES PASSED")


if __name__ == "__main__":
    sys.exit(main())
