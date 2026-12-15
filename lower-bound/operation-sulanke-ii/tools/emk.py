"""Operation Sulanke II kernel: exact colouring, fractional colouring and planarity tools.

Independent of the solver infrastructure (does not import tools/). Evidence produced here:
  * positive colourings are checked edge by edge (check_colouring);
  * non-k-colourability is certified by a DRAT trace on a regenerated plain CNF (drat_certify);
  * fractional chromatic numbers are certified by exact rational primal/dual pairs
    (frac_certificate + check_frac), with the maximum-weight independent set computed by an
    exact integer branch and bound on bitmasks.
Heuristic outputs (SAT answers without proofs, LP floats) are never reported as evidence.
"""
from fractions import Fraction
from itertools import combinations
import json, math, os, subprocess, tempfile, hashlib
from pathlib import Path

import networkx as nx

ROOT = Path(__file__).resolve().parents[3]
NATIVE = ROOT / "artifacts" / "tmp" / "native" / "bin"


# ---------------------------------------------------------------- input / output
def load(path):
    """Return (n, edges, E1, E2) from any of the repository's two-layer formats."""
    d = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    n = d.get("num_vertices", d.get("n"))
    E1 = E2 = None
    for a, b in (("edges_part1", "edges_part2"), ("E1", "E2")):
        if a in d:
            E1 = norm(d[a]); E2 = norm(d[b])
    if "edges" in d:
        edges = norm(d["edges"])
    else:
        edges = tuple(sorted(set(E1) | set(E2)))
    if n is None:
        n = 1 + max(max(e) for e in edges)
    return n, edges, E1, E2


def norm(raw):
    return tuple(sorted({tuple(sorted(map(int, e))) for e in raw}))


def adj_masks(n, edges):
    A = [0] * n
    for u, v in edges:
        A[u] |= 1 << v; A[v] |= 1 << u
    return A


def adj_sets(n, edges):
    A = [set() for _ in range(n)]
    for u, v in edges:
        A[u].add(v); A[v].add(u)
    return A


def bits(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


def popcount(x):
    return bin(x).count("1")


# ---------------------------------------------------------------- planarity
def is_planar(n, edges):
    G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(edges)
    return nx.check_planarity(G)[0]


def check_split(n, edges, E1, E2):
    """Exact union equality, disjointness and planarity of both layers."""
    s1, s2 = set(E1), set(E2)
    assert not (s1 & s2), "layers share an edge"
    assert s1 | s2 == set(edges), "layers do not cover the graph"
    return is_planar(n, E1) and is_planar(n, E2)


# ---------------------------------------------------------------- colouring
def check_colouring(n, edges, col, k=None):
    assert len(col) == n
    for u, v in edges:
        if col[u] == col[v]:
            return False
    return k is None or len(set(col)) <= k


def greedy_clique(n, A):
    best = []
    order = sorted(range(n), key=lambda v: -popcount(A[v]))
    for s in order[:min(n, 40)]:
        cl = [s]; cand = A[s]
        for v in order:
            if cand >> v & 1:
                cl.append(v); cand &= A[v]
        if len(cl) > len(best):
            best = cl
    return best


def cnf(n, edges, k, anchor=None):
    """Plain k-colouring CNF. var(v,c) = v*k+c+1. Optional clique anchor units."""
    cl = [[v * k + c + 1 for c in range(k)] for v in range(n)]
    for u, v in edges:
        for c in range(k):
            cl.append([-(u * k + c + 1), -(v * k + c + 1)])
    if anchor:
        for c, v in enumerate(anchor[:k]):
            cl.append([v * k + c + 1])
    return n * k, cl


def kcolour(n, edges, k, anchor=True, solver="cadical195", assumptions=()):
    """Return a proper k-colouring (list) or None. SAT answers are checked; UNSAT is unproved."""
    from pysat.solvers import Solver
    A = adj_masks(n, edges)
    anc = greedy_clique(n, A) if anchor else None
    if anc and len(anc) > k:
        return None
    nv, cls = cnf(n, edges, k, anc)
    with Solver(name=solver, bootstrap_with=cls) as s:
        if not s.solve(assumptions=list(assumptions)):
            return None
        model = set(x for x in s.get_model() if x > 0)
    col = []
    for v in range(n):
        for c in range(k):
            if v * k + c + 1 in model:
                col.append(c); break
    assert check_colouring(n, edges, col, k)
    return col


def chromatic(n, edges, lo=1, hi=None):
    """Exact chromatic number by SAT (UNSAT answers unproved). Returns (chi, colouring)."""
    k = max(lo, 1)
    while True:
        c = kcolour(n, edges, k)
        if c is not None:
            return k, c
        k += 1


def write_cnf(path, nv, cls):
    with open(path, "w") as f:
        f.write(f"p cnf {nv} {len(cls)}\n")
        for c in cls:
            f.write(" ".join(map(str, c)) + " 0\n")


def drat_certify(n, edges, k, outdir, name, anchor=True, timeout=600):
    """Prove non-k-colourability: CNF (with optional verified-clique anchor), CaDiCaL DRAT, drat-trim.

    The anchor is a clique of the graph (checked here); fixing its colours to 0..q-1 is sound by
    colour symmetry. Returns a dict with hashes and the drat-trim verdict."""
    A = adj_masks(n, edges)
    anc = greedy_clique(n, A) if anchor else None
    if anc:
        for a, b in combinations(anc, 2):
            assert A[a] >> b & 1
    nv, cls = cnf(n, edges, k, anc)
    outdir = Path(outdir); outdir.mkdir(parents=True, exist_ok=True)
    cnfp = outdir / f"{name}.cnf"; prf = outdir / f"{name}.drat"
    write_cnf(cnfp, nv, cls)
    r = subprocess.run([str(NATIVE / "cadical"), "-q", "--no-binary", str(cnfp), str(prf)],
                       capture_output=True, text=True, timeout=timeout)
    if r.returncode != 20:
        return {"status": "NOT_UNSAT", "rc": r.returncode}
    t = subprocess.run([str(NATIVE / "drat-trim"), str(cnfp), str(prf)], capture_output=True,
                       text=True, timeout=timeout)
    ok = "s VERIFIED" in t.stdout
    h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
    res = {"status": "VERIFIED" if ok else "FAILED", "k": k, "anchor": anc,
           "cnf": cnfp.name, "cnf_sha256": h(cnfp), "proof": prf.name,
           "proof_bytes": prf.stat().st_size, "proof_sha256": h(prf)}
    return res


# ---------------------------------------------------------------- independent sets
def maximal_independent_sets(n, A, limit=10**7):
    """All maximal independent sets as bitmasks (Bron-Kerbosch with pivot on the complement)."""
    full = (1 << n) - 1
    NA = [full & ~A[v] & ~(1 << v) for v in range(n)]
    out = []

    def bk(R, P, X):
        if not P and not X:
            out.append(R)
            if len(out) > limit:
                raise RuntimeError("too many maximal independent sets")
            return
        u = max(bits(P | X), key=lambda w: popcount(P & NA[w]))
        for v in list(bits(P & ~NA[u])):
            bk(R | 1 << v, P & NA[v], X & NA[v])
            P &= ~(1 << v); X |= 1 << v

    bk(0, full, 0)
    return out


def max_weight_independent(n, A, w):
    """Exact maximum of sum w over independent sets (w nonnegative integers). Returns (value, mask)."""
    order = sorted(range(n), key=lambda v: -w[v])
    best = [0, 0]
    full = (1 << n) - 1
    NA = [full & ~A[v] & ~(1 << v) for v in range(n)]
    wl = w

    def bound(P):
        return sum(wl[v] for v in bits(P))

    def rec(R, val, P):
        if val > best[0]:
            best[0], best[1] = val, R
        if not P:
            return
        # simple colouring bound: greedy clique cover of P in G (each clique contributes its max weight)
        rest = P; ub = 0
        while rest:
            v = max(bits(rest), key=lambda x: wl[x])
            cl = 1 << v; cand = rest & A[v]
            while cand:
                u = max(bits(cand), key=lambda x: wl[x])
                cl |= 1 << u; cand &= A[u]
            ub += wl[v]
            rest &= ~cl
        if val + ub <= best[0]:
            return
        v = max(bits(P), key=lambda x: wl[x])
        rec(R | 1 << v, val + wl[v], P & NA[v])
        rec(R, val, P & ~(1 << v))

    rec(0, 0, full)
    return best[0], best[1]


def alpha(n, A):
    return max_weight_independent(n, A, [1] * n)[0]


# ---------------------------------------------------------------- fractional colouring
def frac_lp(n, A, sets=None, iters=400):
    """Column generation LP for chi_f. Returns (value, primal dict mask->x, dual list y)."""
    from scipy.optimize import linprog
    import numpy as np
    if sets is None:
        sets = []
        # seed with greedy maximal independent sets covering every vertex
        full = (1 << n) - 1
        for v in range(n):
            S = 1 << v; P = full & ~A[v] & ~(1 << v)
            for u in range(n):
                if P >> u & 1:
                    S |= 1 << u; P &= ~A[u] & ~(1 << u)
            sets.append(S)
        sets = list(dict.fromkeys(sets))
    for _ in range(iters):
        M = np.array([[1.0 if S >> v & 1 else 0.0 for S in sets] for v in range(n)])
        res = linprog(np.ones(len(sets)), A_ub=-M, b_ub=-np.ones(n), bounds=(0, None),
                      method="highs")
        y = -res.ineqlin.marginals
        # pricing: max weight independent set with weights y (scaled to integers)
        scale = 10**6
        wi = [max(0, int(round(yy * scale))) for yy in y]
        val, S = max_weight_independent(n, A, wi)
        if val <= scale * (1 + 1e-7) or S in sets:
            break
        sets.append(S)
    x = {S: res.x[i] for i, S in enumerate(sets) if res.x[i] > 1e-9}
    return res.fun, x, list(y), sets


def frac_certificate(n, A, maxden=10**4):
    """Exact rational bounds lower <= chi_f <= upper with explicit certificates."""
    val, x, y, sets = frac_lp(n, A)
    yq = [max(Fraction(0), Fraction(v).limit_denominator(maxden)) for v in y]
    L = math.lcm(*[q.denominator for q in yq]) if yq else 1
    wi = [int(q * L) for q in yq]
    mw, _ = max_weight_independent(n, A, wi)
    lower = Fraction(sum(wi), mw)
    best = None
    for D in sorted({L, 2 * L, 6 * L, 12 * L, 60 * L, 720, 5040, maxden}):
        xq = {S: Fraction(v).limit_denominator(D) for S, v in x.items()}
        xq = {S: q for S, q in xq.items() if q > 0}
        cov = [sum((q for S, q in xq.items() if S >> v & 1), Fraction(0)) for v in range(n)]
        # repair any deficit with singleton classes (keeps the certificate exact and valid)
        for v in range(n):
            if cov[v] < 1:
                s1 = 1 << v
                xq[s1] = xq.get(s1, Fraction(0)) + (1 - cov[v])
        up = sum(xq.values())
        if best is None or up < best[0]:
            best = (up, xq)
        if up == lower:
            break
    upper, xs = best
    return {"lower": lower, "upper": upper, "dual_weights": wi, "dual_mwis": mw,
            "primal": xs}


def check_frac(n, A, cert):
    """Independently verify a fractional certificate. Returns (lower, upper)."""
    wi = cert["dual_weights"]
    mw, _ = max_weight_independent(n, A, wi)
    assert mw == cert["dual_mwis"]
    lower = Fraction(sum(wi), mw)
    xs = cert["primal"]
    for S in xs:
        for u in bits(S):
            assert A[u] & S == 0
    for v in range(n):
        assert sum((q for S, q in xs.items() if S >> v & 1), Fraction(0)) >= 1
    upper = sum(xs.values(), Fraction(0))
    return lower, upper


# ---------------------------------------------------------------- criticality
def critical_report(n, edges, k):
    """For a graph believed non-k-colourable: k-colourings of every G-v and every G-e.

    Returns dict with lists of non-critical vertices/edges (no k-colouring found => noncritical
    according to an unproved SAT answer) and witness colourings for the critical ones."""
    vw, ew, vbad, ebad = {}, {}, [], []
    for v in range(n):
        keep = [u for u in range(n) if u != v]
        idx = {u: i for i, u in enumerate(keep)}
        E = [(idx[a], idx[b]) for a, b in edges if a != v and b != v]
        c = kcolour(n - 1, E, k)
        if c is None:
            vbad.append(v)
        else:
            full = [None] * n
            for u in keep:
                full[u] = c[idx[u]]
            full[v] = -1
            vw[v] = full
    for e in edges:
        E = [f for f in edges if f != e]
        c = kcolour(n, E, k)
        if c is None:
            ebad.append(e)
        else:
            ew[e] = c
    return {"vertex_noncritical": vbad, "edge_noncritical": ebad, "vertex_witness": vw,
            "edge_witness": ew}


def induced(n, edges, keep):
    keep = sorted(keep)
    idx = {u: i for i, u in enumerate(keep)}
    E = [(idx[a], idx[b]) for a, b in edges if a in idx and b in idx]
    return len(keep), E, keep


def vertex_critical_core(n, edges, k, order=None):
    """Greedy deletion to a vertex-critical non-k-colourable induced subgraph (unproved UNSAT)."""
    alive = set(range(n))
    A = adj_sets(n, edges)
    order = order or sorted(range(n), key=lambda v: len(A[v]))
    for v in order:
        trial = alive - {v}
        m, E, _ = induced(n, edges, trial)
        if kcolour(m, E, k) is None:
            alive = trial
    return sorted(alive)


def edge_critical_subgraph(n, edges, k):
    """Greedy edge deletion to an edge-minimal non-k-colourable subgraph (unproved UNSAT)."""
    E = list(edges)
    i = 0
    while i < len(E):
        trial = E[:i] + E[i + 1:]
        if kcolour(n, trial, k) is None:
            E = trial
        else:
            i += 1
    return E


def complement_components(n, A):
    full = (1 << n) - 1
    NA = [full & ~A[v] & ~(1 << v) for v in range(n)]
    seen = 0; comps = []
    for v in range(n):
        if seen >> v & 1:
            continue
        comp = 1 << v; frontier = 1 << v
        while frontier:
            u = (frontier & -frontier).bit_length() - 1
            frontier &= frontier - 1
            new = NA[u] & ~comp
            comp |= new; frontier |= new
        seen |= comp
        comps.append(sorted(bits(comp)))
    return comps
