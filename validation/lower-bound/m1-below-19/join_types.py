"""Which 10-critical graphs on at most 18 vertices could be one edge from biplanar?

Milestone M1 of lower-bound/PROOF_MAP.md asks for a 10-chromatic graph G with
beta(G) <= 1: deleting some edge leaves a biplanar graph. A 10-critical
subgraph keeps beta <= 1, so G may be taken 10-critical.

Gallai (1963): a k-critical graph on at most 2k - 2 vertices has a disconnected
complement. So for n <= 18 the graph is a join
    G = K_a v F_1 v ... v F_r,
where each F_j is k_j-critical with connected complement, k_j >= 3, |F_j| >= 2k_j - 1,
and a + sum k_j = 10. 3-critical factors are odd cycles.

Budget: G - e is biplanar, so every subgraph S on at least 3 vertices has
e(S) <= 6|S| - 11. Factor edges obey Kostochka-Yancey,
    e(F) >= ((k+1)(k-2)|F| - k(k-3)) / (2(k-1)),
with equality only for k-Ore graphs, and the non-Ore bound of SRC-0020
Theorem 6 (y_k = max(2k-6, k^2-5k+2) in place of k(k-3)), as in CLM-0142.

This script enumerates every type with n <= 18 and prints those whose
cheapest member still fits the budget. Standard library only.
"""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import ceil


def ky(k, m, nonore=False):
    if k == 3:
        return m  # odd cycle
    y = max(2 * k - 6, k * k - 5 * k + 2) if nonore else k * (k - 3)
    return ceil(Fraction((k + 1) * (k - 2) * m - y, 2 * (k - 1)))


def factor_options(k, mmax):
    """(m, cheapest edge count, label) for join-irreducible k-critical factors."""
    out = []
    for m in range(2 * k - 1, mmax + 1):
        if k == 3:
            if m % 2:
                out.append((m, m, f"C{m}"))
            continue
        ore = ky(k, m)
        if (m - 1) % (k - 1) == 0:  # k-Ore graphs have |F| = 1 mod (k-1)
            out.append((m, ore, f"{k}-Ore/{m}"))
        out.append((m, ky(k, m, nonore=True), f"non-Ore {k}-critical/{m}"))
    return out


def types(nmax=18):
    found = []
    for a in range(0, 11):
        rest = 10 - a
        # multisets of factor chromatic numbers k_j >= 3 summing to rest
        for r in range(0, rest // 3 + 1):
            for ks in combinations_with_replacement(range(3, rest + 1), r):
                if sum(ks) != rest:
                    continue
                if r == 0 and a != 10:
                    continue
                stack = [((), ())]
                for k in ks:
                    stack = [(ms + (m,), fs + ((f, lab),)) for ms, fs in stack
                             for m, f, lab in factor_options(k, nmax - a)]
                for ms, fs in stack:
                    n = a + sum(ms)
                    if n > nmax:
                        continue
                    e = a * (a - 1) // 2 + a * sum(ms) + sum(f for f, _ in fs)
                    e += sum(ms[i] * ms[j] for i in range(len(ms)) for j in range(i + 1, len(ms)))
                    if e <= 6 * n - 11:
                        found.append((a, ks, ms, [lab for _, lab in fs], n, e, 6 * n - 11))
    return found


if __name__ == "__main__":
    rows = types()
    for a, ks, ms, labs, n, e, cap in rows:
        name = " v ".join(([f"K{a}"] if a else []) + labs)
        print(f"{name:40s} n={n:2d}  cheapest e={e:3d}  budget 6n-11={cap}")
    print(f"{len(rows)} types fit the budget")
