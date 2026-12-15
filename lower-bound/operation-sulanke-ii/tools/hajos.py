"""Hajós joins of biplanar graphs: construction, layer bookkeeping and the fractional criterion.

Hajós join H = (G1 - x y1) u (G2 - x' y2), x = x', plus y1 y2.

Fractional criterion (proved in HAJOS.md): for t >= 3,
    chi_f(H) <= t  <=>  tau_t(G1, x y1) + tau_t(G2, x' y2) <= 1,
where tau_t(G, xy) is the least mass of sets containing both x and y over fractional colourings of
G - xy of total mass t with every vertex covered exactly once.

Layer bookkeeping: if both deleted edges lie on page 1 (swap G2's pages if needed), the pages
P = (P1 - e1) +_x (P2 - e2) + y1y2 and Q = Q1 +_x Q2 are planar. Every output is re-checked.
"""
import sys
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import emk


def join(g1, e1, g2, e2):
    """g = (n, E1, E2). e1=(x,y1) in g1, e2=(x2,y2) in g2. Returns (n, E1, E2) and label maps."""
    n1, A1, B1 = g1; n2, A2, B2 = g2
    x, y1 = e1; x2, y2 = e2
    e1s = tuple(sorted(e1)); e2s = tuple(sorted(e2))
    # page of deleted edges: make both on page A
    if e1s not in set(A1):
        A1, B1 = B1, A1
    if e2s not in set(A2):
        A2, B2 = B2, A2
    assert e1s in set(A1) and e2s in set(A2)
    # relabel G2: x2 -> x, others -> n1 + i
    m2 = {}
    k = n1
    for v in range(n2):
        if v == x2:
            m2[v] = x
        else:
            m2[v] = k; k += 1
    n = k
    P = [e for e in A1 if e != e1s] + [tuple(sorted((m2[a], m2[b]))) for a, b in A2 if (a, b) != e2s]
    P.append(tuple(sorted((y1, m2[y2]))))
    Q = list(B1) + [tuple(sorted((m2[a], m2[b]))) for a, b in B2]
    P = sorted(set(P)); Q = sorted(set(Q) - set(P))
    return (n, P, Q), m2


def tau_lp(n, A, x, y, t, sets=None, iters=300):
    """LP value tau_t for graph with adjacency masks A (x,y nonadjacent): min mass on sets
    containing x and y, s.t. total mass <= t, coverage >= 1 (coverage-exact can be assumed by
    shrinking sets). Column generation; returns float and the column set."""
    from scipy.optimize import linprog
    import numpy as np
    if sets is None:
        val, xs, y_, sets = emk.frac_lp(n, A)
        sets = list(sets)
    both = (1 << x) | (1 << y)
    for _ in range(iters):
        c = np.array([1.0 if (S & both) == both else 0.0 for S in sets])
        M = np.array([[1.0 if S >> v & 1 else 0.0 for S in sets] for v in range(n)])
        A_ub = np.vstack([-M, np.ones((1, len(sets)))])
        b_ub = np.concatenate([-np.ones(n), [t]])
        res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=(0, None), method="highs")
        if res.status != 0:
            return None, sets
        duals = -res.ineqlin.marginals  # >= 0 for coverage rows, and mu for mass row
        yv = duals[:n]; mu = -res.ineqlin.marginals[n]  # mass constraint dual (<=0 in min form)
        mu = res.ineqlin.marginals[n]  # nonpositive
        # reduced cost of set S: c_S - sum_{v in S} y_v - mu  (mu <= 0 so -mu >= 0)
        # price: find S maximizing sum y_v + mu - c_S ; separately for S containing both / not
        best = None
        scale = 10**6
        wi = [max(0, int(round(v * scale))) for v in yv]
        val, S = emk.max_weight_independent(n, A, wi)
        rc = 0.0 + (1.0 if (S & both) == both else 0.0) - val / scale + (-mu)
        # also try best set avoiding the pair (x not both)
        cands = [(rc, S)]
        for drop in (x, y):
            w2 = list(wi); w2[drop] = 0
            v2, S2 = emk.max_weight_independent(n, A, w2)
            S2 &= ~(1 << drop)
            rc2 = (1.0 if (S2 & both) == both else 0.0) - sum(wi[u] for u in emk.bits(S2)) / scale + (-mu)
            cands.append((rc2, S2))
        rc, S = min(cands)
        if rc >= -1e-9 or S in sets:
            break
        sets.append(S)
    return res.fun, sets


def tau(n, A, x, y, t):
    """Exact-enough tau_t using all maximal independent sets of G - xy plus their x/y-deleted
    variants (WLOG by the superset/shrinking argument in HAJOS.md). Float LP value."""
    from scipy.optimize import linprog
    import numpy as np
    mis = emk.maximal_independent_sets(n, A)
    both = (1 << x) | (1 << y)
    cols = set(mis)
    for M in mis:
        if (M & both) == both:
            cols.add(M & ~(1 << x)); cols.add(M & ~(1 << y))
    cols = sorted(cols)
    c = np.array([1.0 if (S & both) == both else 0.0 for S in cols])
    M_ = np.array([[1.0 if S >> v & 1 else 0.0 for S in cols] for v in range(n)])
    A_ub = np.vstack([-M_, np.ones((1, len(cols)))])
    b_ub = np.concatenate([-np.ones(n), [t]])
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=(0, None), method="highs")
    return res.fun if res.status == 0 else None


def delete_edge(n, E, e):
    e = tuple(sorted(e))
    return [f for f in E if f != e]
