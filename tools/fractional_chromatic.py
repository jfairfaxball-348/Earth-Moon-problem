"""Exact fractional chromatic number of a small graph, in pure Python (no LP library).

chi_f(G) = min sum x_I over independent sets I with sum_{I containing v} x_I >= 1 for every v
         = max sum w_v over w >= 0 with sum_{v in I} w_v <= 1 for every independent set I.

Floating-point dual simplex on the covering LP over all maximal independent sets (weights are
non-negative, so maximal sets suffice for the packing side), then exact rational certificates:

- upper bound: a rational fractional colouring, checked exactly (every vertex covered >= 1);
- lower bound: integer vertex weights and the exact maximum weight of an independent set over the
  complete list of maximal independent sets (the S025 / Agent C weighted-independence certificate).

When the two agree the value is exact. Intended for n up to about 40 with small independence number.

    python tools/fractional_chromatic.py GRAPH.json [...]     (num_vertices + edges, or edges_part1/2)
"""

from fractions import Fraction
import json
from math import lcm
from pathlib import Path
import sys


class TooManySets(Exception):
    """More maximal independent sets than the caller allowed."""


def maximal_independent_sets(n, edges, limit=None):
    """All maximal independent sets, as bitmasks (Bron-Kerbosch with pivoting on the complement).

    Raises TooManySets once more than `limit` sets have been found."""
    adjacency = [0] * n
    for u, v in edges:
        adjacency[u] |= 1 << v
        adjacency[v] |= 1 << u
    full = (1 << n) - 1
    non = [full & ~adjacency[v] & ~(1 << v) for v in range(n)]  # complement neighbourhoods
    out = []

    def expand(r, p, x):
        if not p and not x:
            out.append(r)
            if limit is not None and len(out) > limit:
                raise TooManySets(limit)
            return
        pivot_pool = p | x
        u = max((w for w in range(n) if pivot_pool >> w & 1), key=lambda w: (p & non[w]).bit_count())
        candidates = p & ~non[u]
        while candidates:
            v = (candidates & -candidates).bit_length() - 1
            candidates &= candidates - 1
            expand(r | 1 << v, p & non[v], x & non[v])
            p &= ~(1 << v)
            x |= 1 << v

    expand(0, full, 0)
    return out


def _dual_simplex(n, sets, tolerance=1e-9, limit=200000):
    """min sum x_I s.t. sum_{I contains v} x_I >= 1 (rows v), x >= 0, by dual simplex.

    Tableau rows: -A^T x + s = -1 with slack basis (dual feasible since every cost is 1).
    Returns (x per set index, w per vertex) as floats.
    """
    columns = len(sets)
    width = columns + n
    tableau = []
    for v in range(n):
        row = [0.0] * (width + 1)
        for j, mask in enumerate(sets):
            if mask >> v & 1:
                row[j] = -1.0
        row[columns + v] = 1.0
        row[width] = -1.0
        tableau.append(row)
    cost = [1.0] * columns + [0.0] * n + [0.0]  # reduced costs; last entry is -objective
    basis = [columns + v for v in range(n)]
    for _ in range(limit):
        r = min(range(n), key=lambda i: tableau[i][width])
        if tableau[r][width] >= -tolerance:
            break
        row = tableau[r]
        best, entering = None, None
        for j in range(width):
            if row[j] < -tolerance:
                ratio = cost[j] / -row[j]
                if best is None or ratio < best - tolerance:
                    best, entering = ratio, j
        if entering is None:
            raise ValueError("covering LP infeasible (cannot happen for a graph)")
        pivot = row[entering]
        row = [value / pivot for value in row]
        tableau[r] = row
        for i in range(n):
            if i != r and tableau[i][entering] != 0.0:
                factor = tableau[i][entering]
                other = tableau[i]
                tableau[i] = [a - factor * b for a, b in zip(other, row)]
        factor = cost[entering]
        if factor != 0.0:
            cost = [a - factor * b for a, b in zip(cost, row)]
        basis[r] = entering
    else:
        raise RuntimeError("dual simplex did not converge")
    x = [0.0] * columns
    for i, j in enumerate(basis):
        if j < columns:
            x[j] = tableau[i][width]
    w = [cost[columns + v] for v in range(n)]  # duals = reduced costs of the slacks
    return x, w


def fractional_chromatic(n, edges, denominator=10000, limit=None):
    """Return a dict with exact lower and upper bounds (Fractions) and their certificates.

    `limit` caps the number of maximal independent sets (TooManySets beyond it)."""
    edges = [tuple(e) for e in edges]
    if n == 0:
        return {"lower": Fraction(0), "upper": Fraction(0), "exact": True, "maximal_independent_sets": 0}
    sets = maximal_independent_sets(n, edges, limit)
    x, w = _dual_simplex(n, sets)
    # upper bound: rational fractional colouring, repaired so every vertex is covered >= 1 exactly
    colouring = {}
    for j, value in enumerate(x):
        if value > 1e-12:
            colouring[j] = Fraction(value).limit_denominator(denominator)
    cover = [Fraction(0)] * n
    for j, value in colouring.items():
        for v in range(n):
            if sets[j] >> v & 1:
                cover[v] += value
    for v in range(n):
        if cover[v] < 1:  # top up with any maximal set containing v (keeps it a valid cover)
            j = next(k for k, s in enumerate(sets) if s >> v & 1)
            extra = 1 - cover[v]
            colouring[j] = colouring.get(j, Fraction(0)) + extra
            for u in range(n):
                if sets[j] >> u & 1:
                    cover[u] += extra
    upper = sum(colouring.values(), Fraction(0))
    # lower bound: integer weights, exact maximum weight of an independent set
    rational = [Fraction(max(0.0, value)).limit_denominator(denominator) for value in w]
    scale = lcm(*(q.denominator for q in rational)) if rational else 1
    weights = [int(q * scale) for q in rational]
    capacity = max(sum(weights[v] for v in range(n) if s >> v & 1) for s in sets)
    lower = Fraction(sum(weights), capacity) if capacity else Fraction(0)
    assert all(c >= 1 for c in cover) and lower <= upper
    return {"lower": lower, "upper": upper, "exact": lower == upper,
            "weights": weights, "capacity": capacity,
            "colouring": [[[v for v in range(n) if sets[j] >> v & 1], str(value)]
                          for j, value in sorted(colouring.items()) if value],
            "maximal_independent_sets": len(sets),
            "independence_number": max(s.bit_count() for s in sets)}


def read_graph(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    edges = data.get("edges") or (data.get("edges_part1", []) + data.get("edges_part2", []))
    n = data.get("num_vertices") or data.get("n") or 1 + max(max(e) for e in edges)
    return n, sorted({tuple(sorted(map(int, e))) for e in edges})


if __name__ == "__main__":
    for name in sys.argv[1:]:
        n, edges = read_graph(name)
        result = fractional_chromatic(n, edges)
        print(json.dumps({"graph": name, "n": n, "m": len(edges), "chi_f_lower": str(result["lower"]),
                          "chi_f_upper": str(result["upper"]), "exact": result["exact"],
                          "alpha": result["independence_number"],
                          "maximal_independent_sets": result["maximal_independent_sets"]}))
