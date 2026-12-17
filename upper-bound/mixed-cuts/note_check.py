"""Checks for the standalone separator note (NOTE.md).

Run with standard Python 3.10+ and assertions enabled:

    python -B -S note_check.py

1. Brute force.  For small graphs, confirm vertex-criticality, then test the
   inequality  W + sum_S (d(v) - q + 1) >= q  on every partition A, B, S
   with A, B nonempty.  At each equality case, run the reduction of the
   proof and confirm its predictions: every vertex of S is assigned, every
   assignment is tight, and the final edge cut has exactly q edges, with
   one side's endpoints monochromatic and the other's rainbow in the
   colourings found.
2. The rate lemma.  Compute c_q(a, b, d) by enumerating the random colour
   set directly for 4 <= q <= 15, compare with the closed binomial formula,
   and check c_q < w on every reduced profile.  Check the formula version
   for 16 <= q <= 40 as a numerical cross-check of the analytic proof, and
   check the three closed forms used in the short cases.

This script is independent of verify.py, audit.py and pair.py.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb, perm

if not __debug__:
    raise RuntimeError("Enable assertions")


# ---------------------------------------------------------------- graphs

def build(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        assert u != v
        adj[u].add(v)
        adj[v].add(u)
    return adj


def colouring(adj, verts, k):
    """Return a proper k-colouring of the induced subgraph on verts, or None."""
    verts = sorted(verts, key=lambda v: -len(adj[v]))
    vs = set(verts)
    col = {}

    def go(i, used_max):
        if i == len(verts):
            return True
        v = verts[i]
        seen = {col[u] for u in adj[v] if u in col and u in vs}
        for c in range(min(k, used_max + 2)):
            if c not in seen:
                col[v] = c
                if go(i + 1, max(used_max, c)):
                    return True
                del col[v]
        return False

    return dict(col) if go(0, -1) else None


def chromatic(adj, verts):
    k = 0
    while colouring(adj, verts, k) is None:
        k += 1
    return k


def cycle(n):
    return [(i, (i + 1) % n) for i in range(n)]


def complete(n):
    return list(combinations(range(n), 2))


def join(g1, g2):
    (n1, e1), (n2, e2) = g1, g2
    edges = list(e1) + [(n1 + u, n1 + v) for u, v in e2]
    edges += [(u, n1 + v) for u in range(n1) for v in range(n2)]
    return n1 + n2, edges


def wheel(r):
    return r + 1, cycle(r) + [(r, i) for i in range(r)]


def hajos_complete(m):
    """Hajos join of two copies of K_m."""
    first = [(u, v) for u, v in complete(m) if (u, v) != (0, 1)]
    second = [(u, v) for u, v in complete(m) if (u, v) != (0, 1)]
    # Second copy: its vertex 0 is identified with vertex 0 of the first.
    relabel = {0: 0}
    for i in range(1, m):
        relabel[i] = m - 1 + i
    edges = first + [(relabel[u], relabel[v]) for u, v in second]
    edges.append((1, relabel[1]))
    return 2 * m - 1, edges


GROTZSCH = (11, cycle(5) + [(5 + i, (i + 1) % 5) for i in range(5)]
            + [(5 + i, (i - 1) % 5) for i in range(5)]
            + [(10, 5 + i) for i in range(5)])
MOSER = (7, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3), (0, 4), (0, 5), (4, 5),
             (4, 6), (5, 6), (3, 6)])

GRAPHS = [
    ("C5", (5, cycle(5))), ("C7", (7, cycle(7))),
    ("K4", (4, complete(4))), ("K6", (6, complete(6))),
    ("W5", wheel(5)), ("W7", wheel(7)), ("W9", wheel(9)),
    ("Grotzsch", GROTZSCH), ("Moser spindle", MOSER),
    ("Hajos(K4,K4)", hajos_complete(4)), ("Hajos(K5,K5)", hajos_complete(5)),
    ("C5+K2", join((5, cycle(5)), (2, complete(2)))),
    ("C5+K3", join((5, cycle(5)), (3, complete(3)))),
    ("C5+C5", join((5, cycle(5)), (5, cycle(5)))),
    ("C7+C5", join((7, cycle(7)), (5, cycle(5)))),
    ("W7+C5", join(wheel(7), (5, cycle(5)))),
]


def reduce_partition(adj, q, lab):
    """Run the reduction of the proof in index order.

    Returns the final labels and whether every assignment was tight.
    Labels: 0 = A, 1 = B, 2 = S.
    """
    lab = list(lab)
    tight = True
    moved = True
    while moved:
        moved = False
        for v in range(len(lab)):
            if lab[v] != 2:
                continue
            w = len(adj[v]) - q + 1
            a = sum(lab[u] == 0 for u in adj[v])
            b = sum(lab[u] == 1 for u in adj[v])
            if a <= w:
                lab[v] = 1          # few neighbours in A: join B
                tight &= a == w
                moved = True
            elif b <= w:
                lab[v] = 0
                tight &= b == w
                moved = True
    return lab, tight


def brute_force():
    print("1. Brute force on vertex-critical graphs")
    total_partitions = 0
    for name, (n, edges) in GRAPHS:
        adj = build(n, edges)
        chi = chromatic(adj, range(n))
        assert all(chromatic(adj, set(range(n)) - {v}) == chi - 1 for v in range(n)), name
        q = chi - 1
        best = None
        equality = 0
        for lab in product(range(3), repeat=n):
            if 0 not in lab or 1 not in lab:
                continue
            total_partitions += 1
            W = sum(1 for u, v in edges if {lab[u], lab[v]} == {0, 1})
            value = W + sum(len(adj[v]) - q + 1 for v in range(n) if lab[v] == 2)
            assert value >= q, (name, lab, value)
            best = value if best is None else min(best, value)
            if value > q:
                continue
            equality += 1
            final, tight = reduce_partition(adj, q, lab)
            assert 2 not in final and tight, (name, lab, final)
            cut = [(u, v) if final[u] == 0 else (v, u)
                   for u, v in edges if {final[u], final[v]} == {0, 1}]
            assert len(cut) == q, (name, lab, cut)
            ca = colouring(adj, [v for v in range(n) if final[v] == 0], q)
            cb = colouring(adj, [v for v in range(n) if final[v] == 1], q)
            ends_a = [ca[x] for x, _ in cut]
            ends_b = [cb[y] for _, y in cut]
            a_mono = len(set(ends_a)) == 1 and len(set(ends_b)) == q
            b_mono = len(set(ends_b)) == 1 and len(set(ends_a)) == q
            assert a_mono or b_mono, (name, lab, cut)
        count = 3 ** n - 2 * 2 ** n + 1
        print(f"  {name:14} n={n:2} q={q}  partitions={count:8}"
              f"  minimum={best} (bound {q})  equality cases={equality}")
    print(f"  all {total_partitions} partitions satisfy the inequality;"
          " every equality case behaves as the proof predicts")


# ------------------------------------------------------------- rate lemma

def rate_enumerated(q, a, b, d):
    """q E[1[X<=d]/(X+1)] by listing every possible random colour set."""
    h, k = min(q, a), min(q, b)
    forbidden_a = set(range(h))
    total = Fraction(0)
    count = 0
    for forbidden_b in combinations(range(q), k):
        count += 1
        free = q - len(forbidden_a.union(forbidden_b))
        if free <= d:
            total += Fraction(1, free + 1)
    assert count == comb(q, k)
    return q * total / count


def rate_formula(q, a, b, d):
    """The same rate from the hypergeometric law of the list size X."""
    h, k = min(q, a), min(q, b)
    ka, pb = q - h, q - k        # available on the A side, drawn on the B side
    return sum((Fraction(q * comb(ka, x) * comb(h, pb - x), (x + 1) * comb(q, pb))
                for x in range(min(d, pb) + 1)), Fraction(0))


def reduced_profiles(q):
    for w in range(1, q - 2):
        for a in range(w + 1, q - 1):
            for b in range(w + 1, q - 1):
                d = q - 1 + w - a - b
                if d >= 0:
                    yield w, a, b, d


def short_case_forms(q, a, b, d, w):
    """Closed forms used for w = 1, d = 0 and (r, d) = (2, 1), with a <= b."""
    if a > b:
        a, b = b, a
    k, p, r = q - a, q - b, a - w + 1
    forms = []
    if w == 1:
        forms.append(Fraction(perm(p, a - 1), perm(q - 1, a - 1)))
    if d == 0:
        forms.append(Fraction(perm(a, p), perm(q - 1, p - 1)))
    if r == 2 and d == 1:
        forms.append(Fraction(a * (a - 1) * (2 * a - 4 + 3 * k), 2 * (q - 1) * (q - 2)))
    return forms


def rate_lemma():
    print("2. Rate lemma: c_q(a,b,d) < w on every reduced profile")
    for q in range(4, 41):
        profiles = 0
        worst = None
        for w, a, b, d in reduced_profiles(q):
            profiles += 1
            c = rate_formula(q, a, b, d)
            if q <= 15:
                assert c == rate_enumerated(q, a, b, d), (q, a, b, d)
                assert c == rate_formula(q, b, a, d)
            for form in short_case_forms(q, a, b, d, w):
                assert form == c, (q, a, b, d, form, c)
            assert c < w, (q, w, a, b, d, c)
            ratio = c / w
            worst = ratio if worst is None else max(worst, ratio)
        method = "enumeration and formula" if q <= 15 else "formula"
        print(f"  q={q:2}: {profiles:5} profiles by {method:23}  max c/w = {worst}"
              f" ~ {float(worst):.4f}")


if __name__ == "__main__":
    brute_force()
    rate_lemma()
    print("All checks passed.")
