"""Tight-set (LP-boundary) analysis of colouring obstructions.

Let f = w/A be an optimal fractional dual: w nonnegative integers, every independent set has
w(I) <= A, and W = w(V) = k*A. Then every k-colouring partitions V into k independent sets of
weight exactly A ("tight sets"). Hence:

  (P) if the all-ones vector 1_V is not in the GF(p)-span (or Z-span) of the indicator vectors of
      tight independent sets, then chi > k.

This file enumerates tight sets, tests GF(p) span membership exactly, and returns explicit
certificates g with g.1_I = 0 (mod p) for every tight I and g.1_V != 0 (mod p).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import emk


def tight_sets(n, A, w, cap, limit=2 * 10**6):
    """All independent sets I with w(I) == cap (not necessarily maximal; weight-0 vertices optional).

    Weight-0 vertices are excluded from the enumeration: a tight set with extra weight-0 vertices
    is recorded by its positive-weight part (the projection to the support), which is what
    matters for colouring the support.  Consequently a certificate built from these sets must use
    the target 1_supp (proving chi(G[supp]) > k), never 1_V: with 1_V a weight-0 vertex would give
    a spurious certificate g = e_v."""
    supp = [v for v in range(n) if w[v] > 0]
    full = (1 << n) - 1
    NA = [full & ~A[v] & ~(1 << v) for v in range(n)]
    out = []
    supp_sorted = sorted(supp)

    def rec(i, S, val, P):
        if val == cap:
            out.append(S)
            if len(out) > limit:
                raise RuntimeError("too many tight sets")
            return
        for j in range(i, len(supp_sorted)):
            v = supp_sorted[j]
            if P >> v & 1 and val + w[v] <= cap:
                rec(j + 1, S | 1 << v, val + w[v], P & NA[v])

    rec(0, 0, 0, full)
    return out


def gf_span_certificate(n, vectors, target, p=2):
    """Return g (list mod p) with g.v == 0 for all vectors and g.target != 0, or None if target
    lies in the GF(p)-span. vectors/target are bitmasks over n coordinates (0/1 entries)."""
    # Row-reduce the matrix whose rows are the vectors; find the orthogonal complement.
    rows = []
    for m in vectors:
        rows.append([(m >> i) & 1 for i in range(n)])
    # Gaussian elimination mod p
    piv_cols = []
    R = []
    for r in rows:
        r = [x % p for x in r]
        for (c, pr) in zip(piv_cols, R):
            if r[c]:
                f = r[c]
                r = [(a - f * b) % p for a, b in zip(r, pr)]
        nz = next((i for i, x in enumerate(r) if x), None)
        if nz is None:
            continue
        inv = pow(r[nz], p - 2, p)
        r = [(x * inv) % p for x in r]
        # eliminate from existing rows
        for idx in range(len(R)):
            if R[idx][nz]:
                f = R[idx][nz]
                R[idx] = [(a - f * b) % p for a, b in zip(R[idx], r)]
        piv_cols.append(nz); R.append(r)
    t = [(target >> i) & 1 for i in range(n)]
    tt = t[:]
    for (c, pr) in zip(piv_cols, R):
        if tt[c]:
            f = tt[c]
            tt = [(a - f * b) % p for a, b in zip(tt, pr)]
    if not any(tt):
        return None  # target in span
    # Construct g in the null space of R with g.t != 0: free columns basis.
    free = [i for i in range(n) if i not in piv_cols]
    for fcol in free:
        g = [0] * n
        g[fcol] = 1
        for (c, pr) in zip(piv_cols, R):
            g[c] = (-pr[fcol]) % p
        if sum(a * b for a, b in zip(g, t)) % p:
            return g
    raise AssertionError("inconsistent elimination")


def check_certificate(n, vectors, target, g, p):
    for m in vectors:
        assert sum(g[i] for i in range(n) if m >> i & 1) % p == 0
    return sum(g[i] for i in range(n) if target >> i & 1) % p != 0


def exact_tight_cover(n, sets, support_mask):
    """Is there a partition of the support into tight sets? (exact cover by SAT; unproved if UNSAT)."""
    from pysat.solvers import Solver
    from pysat.card import CardEnc
    cl = []
    nv = len(sets)
    top = nv
    for v in range(n):
        if not support_mask >> v & 1:
            continue
        lits = [i + 1 for i, S in enumerate(sets) if S >> v & 1]
        if not lits:
            return False
        enc = CardEnc.equals(lits=lits, bound=1, top_id=top)
        top = max(top, enc.nv)
        cl.extend(enc.clauses)
    with Solver(name="cadical195", bootstrap_with=cl) as s:
        ok = s.solve()
        if ok:
            model = s.get_model()
            return [sets[i] for i in range(nv) if model[i] > 0]
        return None
