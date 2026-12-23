#!/usr/bin/env python3
"""Computer checks of finite statements in arXiv:2612.33470v1.

That preprint claims a proof of the Borodin-Kostochka conjecture. These checks
cover some of its finite steps. They do not check the proof as a whole: see
BK_PREPRINT.md for what was read by hand and what was tested.

    check_bk.py ore      every 5-Ore graph with maximum degree at most 5 whose
                         high graph is a union of cliques (Lemma 6.3); complete
    check_bk.py pack     packings of four-cliques (Lemma 3.1) and the bounds on
                         marginals behind Lemma 3.4, on random graphs
    check_bk.py lists    list colouring by SAT (Lemmas 2.1, 2.7 and 6.5)
    check_bk.py all      the three above, about three minutes
    check_bk.py grow [N] print 5-critical graphs with at most N vertices (default
                         22) built by Ore compositions, one graph6 line each, as
                         input for bk_critical5.cpp
    check_bk.py stored   try to refute the conjecture on the graphs stored in this
                         repository (20 seconds)

Needs networkx and python-sat.
"""
from __future__ import annotations

import itertools
import random
import sys
import warnings

import networkx as nx

warnings.filterwarnings("ignore", message="The hashes produced")


# ---------------------------------------------------------------- 5-Ore graphs
def _new(G, seen):
    key = (G.number_of_nodes(), nx.weisfeiler_lehman_graph_hash(G, iterations=4))
    for H in seen.setdefault(key, []):
        if nx.is_isomorphic(G, H):
            return False
    seen[key].append(G)
    return True


def compositions(M, N):
    """All Ore compositions of M (edge uv deleted) and N (vertex z split) with
    maximum degree at most five."""
    M = nx.convert_node_labels_to_integers(M)
    shift = M.number_of_nodes()
    N = nx.convert_node_labels_to_integers(N, first_label=shift)
    for z in list(N.nodes):
        nb = list(N[z])
        for r in range(1, len(nb)):
            for part in itertools.combinations(nb, r):
                rest = [w for w in nb if w not in part]
                for e in list(M.edges):
                    for u, v in (e, e[::-1]):
                        if M.degree(u) - 1 + r > 5 or M.degree(v) - 1 + len(rest) > 5:
                            continue
                        G = nx.Graph(M.edges)
                        G.add_edges_from(N.edges)
                        G.remove_edge(u, v)
                        G.remove_node(z)
                        G.add_edges_from((u, w) for w in part)
                        G.add_edges_from((v, w) for w in rest)
                        yield nx.convert_node_labels_to_integers(G)


def high_graph(G):
    return G.subgraph([v for v, d in G.degree if d == 5])


def cluster(H):
    return all(H.subgraph(c).number_of_edges() == len(c) * (len(c) - 1) // 2
               for c in nx.connected_components(H))


def from_k5(k, ends):
    """Split k vertices of a K5. ends[i] lists the two neighbours (labels
    0..4) that the first member of pair i keeps."""
    G = nx.Graph()
    side = {}
    for i in range(k):
        for w in range(5):
            if w != i:
                side[i, w] = ("a", i) if w in ends[i] else ("c", i)
    name = lambda i, w: side[i, w] if i < k else ("r", i)
    for i, j in itertools.combinations(range(5), 2):
        G.add_edge(name(i, j), name(j, i))
    for i in range(k):
        tri = [("t", i, s) for s in range(3)]
        G.add_edges_from(itertools.combinations(tri, 2))
        G.add_edges_from((x, t) for x in (("a", i), ("c", i)) for t in tri)
    return G


def listed_forms():
    """The graphs of Lemma "forms": everything obtained from one K5 whose high
    graph is a disjoint union of cliques, and the exceptional form 3."""
    out, seen = [], {}
    for k in range(1, 6):
        choices = [list(itertools.combinations([w for w in range(5) if w != i], 2)) for i in range(k)]
        for ends in itertools.product(*choices):
            G = from_k5(k, ends)
            if cluster(high_graph(G)) and _new(G, seen):
                out.append(("K5 split %d" % k, G))
    G = nx.Graph([("a1", "b1"), ("a2", "b2"), ("p", "d"), ("p", "a1"), ("d", "a2")])
    G.add_edges_from((x, y) for x in ("b1", "b2") for y in ("p", "d"))
    tri, quad = ["t0", "t1", "t2"], ["q0", "q1", "q2", "q3"]
    G.add_edges_from(itertools.combinations(tri, 2))
    G.add_edges_from(itertools.combinations(quad, 2))
    G.add_edges_from((x, t) for x in ("a1", "a2") for t in tri)
    G.add_edges_from([("b1", "q0"), ("b1", "q1"), ("b2", "q2"), ("b2", "q3")])
    assert _new(G, seen)
    out.append(("form 3", G))
    return out


def ore(limit=17):
    # 1. Every 5-Ore graph with maximum degree at most five, by order. A factor
    #    of such a graph is another one, because the three vertices involved in
    #    the last composition had degree four and no other degree changes.
    levels, seen = {5: [nx.complete_graph(5)]}, {}
    forms = listed_forms()
    for n in range(9, limit + 1, 4):
        levels[n] = []
        for a in range(5, n - 3, 4):
            for M in levels[a]:
                for N in levels[n + 1 - a]:
                    for G in compositions(M, N):
                        if _new(G, seen):
                            assert 9 * n - 4 * G.number_of_edges() == 5
                            levels[n].append(G)
        good = [G for G in levels[n] if cluster(high_graph(G))]
        want = [(s, G) for s, G in forms if G.number_of_nodes() == n]
        assert len(good) == len(want) and all(any(nx.is_isomorphic(G, F) for _, F in want) for G in good)
        print(f"  order {n}: {len(levels[n])} 5-Ore graphs with maximum degree 5; the high graph is a "
              f"union of cliques in {len(good)}: {', '.join(s for s, _ in want)}", flush=True)
    assert all(G.number_of_nodes() <= limit for _, G in forms)
    # 2. Larger orders. The high graph of each factor is an induced subgraph of
    #    the high graph of the composition, so both factors are listed too.
    good = [nx.complete_graph(5)] + [G for _, G in forms]
    tried = 0
    for M in good:
        for N in good:
            if M.number_of_nodes() + N.number_of_nodes() - 1 > limit:
                for G in compositions(M, N):
                    tried += 1
                    assert not cluster(high_graph(G)), "a listed pair composes to a larger good graph"
    print(f"  larger orders: none of {tried} compositions of two listed graphs qualifies, so the list is complete")


# ------------------------------------------------------------ packings
def four_cliques(G):
    return [frozenset(q) for q in itertools.combinations(sorted(G), 4)
            if all(G.has_edge(a, b) for a, b in itertools.combinations(q, 2))]


def packings(quads):
    def rec(i, used, cur):
        if i == len(quads):
            yield tuple(cur)
            return
        yield from rec(i + 1, used, cur)
        if not quads[i] & used:
            yield from rec(i + 1, used | quads[i], cur + [quads[i]])
    return rec(0, frozenset(), [])


def value(G, P):
    cov = frozenset().union(*P) if P else frozenset()
    return G.subgraph([v for v in G if v not in cov]).number_of_edges() + 7 * len(P)


def alpha(G):
    best, arg = -1, []
    for P in packings(four_cliques(G)):
        x = value(G, P)
        if x > best:
            best, arg = x, [P]
        elif x == best:
            arg.append(P)
    return best, arg


def tree_components(G):
    """Components with a partition into four-cliques whose contraction, with
    multiplicities, is a tree."""
    t = 0
    for c in nx.connected_components(G):
        H = G.subgraph(c)
        n = len(c)
        if n % 4 or H.number_of_edges() != 6 * (n // 4) + n // 4 - 1:
            continue
        if any(len(P) == n // 4 for P in packings(four_cliques(H))):
            t += 1
    return t


def red(G):
    """The greatest maximizing packing; asserts that it exists."""
    _, arg = alpha(G)
    top = max(arg, key=len)
    assert all(set(P) <= set(top) for P in arg), "no greatest maximizer"
    return top


def random_block_graph(rng):
    G, n = nx.Graph(), 0
    for _ in range(rng.randint(1, 3)):
        s = rng.choice([4, 4, 4, 5, 2, 3])
        G.add_edges_from(itertools.combinations(range(n, n + s), 2))
        n += s
    for _ in range(rng.randint(0, 2)):
        G.add_node(n)
        n += 1
    for _ in range(rng.randint(0, 2 * n)):
        a, b = rng.sample(range(n), 2)
        if rng.random() < 0.6:
            G.add_edge(a, b)
    return G


def pack(trials=4000, seed=1):
    rng = random.Random(seed)
    fives = 0
    for _ in range(trials):
        G = random_block_graph(rng)
        a, _ = alpha(G)
        assert a == G.number_of_edges() + tree_components(G)
        R = red(G)
        cov = set().union(*R) if R else set()
        quads = four_cliques(G)
        assert all(q in R or not q & cov for q in quads), "a red pack meets another four-clique"
        W = G.subgraph([v for v in G if v not in cov])
        assert tree_components(W) == 0
        m = {}
        for x in G:
            rest = G.subgraph([v for v in G if v != x])
            m[x] = a - alpha(rest)[0]
            assert m[x] <= max(4, G.degree(x))
            if x in cov:
                assert m[x] <= 4
            else:
                assert m[x] == W.degree(x) - tree_components(W.subgraph([v for v in W if v != x]))
                assert set(R) <= set(red(rest)), "a deletion lost a red pack"
        for F in itertools.combinations(sorted(G), 5):
            if not all(G.has_edge(u, v) for u, v in itertools.combinations(F, 2)):
                continue
            fives += 1
            assert not set(F) & cov
            U = W.subgraph([v for v in W if v not in F])
            k = {w: sum(1 for v in U if G.has_edge(v, w)) for w in F}
            H = 3 + sum(k.values()) - tree_components(U)
            for w in F:
                assert min(2 * H, 8 + k[w]) <= 2 * m[w] <= 2 * H, "marginal bound fails"
    print(f"  {trials} random graphs, {fives} five-cliques: every statement held")


# ------------------------------------------------------------ list colouring
class Formula:
    def __init__(self):
        from pysat.formula import CNF, IDPool
        self.pool, self.cnf = IDPool(), CNF()

    def var(self, *key):
        return self.pool.id(key)

    def add(self, *lits):
        self.cnf.append(list(lits))

    def at_least(self, lits, k, given=()):
        """Conditional on every literal in `given`, at least k of `lits`."""
        from pysat.card import CardEnc, EncType
        enc = CardEnc.atleast(lits, k, vpool=self.pool, encoding=EncType.seqcounter)
        for c in enc.clauses:
            self.cnf.append([-g for g in given] + c)

    def solve(self):
        from pysat.solvers import Cadical153
        with Cadical153(bootstrap_with=self.cnf.clauses) as s:
            return s.solve()


COL = range(8)


def hall_fails(f, tag, lists, given):
    """If `given` holds, some set X of members has fewer than |X| colours in
    the union of its lists. lists[i][c] is a literal, or None for "absent"."""
    m = len(lists)
    X = [f.var(tag, "x", i) for i in range(m)]
    U = [f.var(tag, "u", c) for c in COL]
    for i, L in enumerate(lists):
        for c in COL:
            if L[c] is not None:
                f.add(*[-g for g in given], -X[i], -L[c], U[c])
    # |X| - |U| >= 1  is  |X| + (8 - |U|) >= 9
    f.at_least(X + [-u for u in U], 9, given)


def outside_formula(m, a):
    """An m-clique F coloured 0..m-1, and h seeing its first a members, that
    cannot be coloured together."""
    f = Formula()
    L = [[f.var("L", i, c) for c in COL] for i in range(m)]
    M = [f.var("M", c) for c in COL]
    for i in range(m):
        f.add(L[i][i])
        f.at_least(L[i], m - 1 if i < a else m - 2)
    f.at_least(M, a - 1)
    for c in COL:
        lists = [[None if (d == c and i < a) else L[i][d] for d in COL] for i in range(m)]
        hall_fails(f, ("eta", c), lists, [M[c]])
    return f, L, M


def outside():
    for m in range(5, 9):
        for a in range(3, m - 1):
            f, L, M = outside_formula(m, a)
            if a > 3:
                assert not f.solve(), ("outside", m, a)
                continue
            assert f.solve(), "the case of three neighbours should be possible"
            wrong = []
            f.at_least(M, 3, [f.var("big")])
            wrong.append(f.var("big"))
            for i in range(m):
                for c in range(m, 8):
                    wrong.append(f.var("w", i, c))
                    f.add(-wrong[-1], L[i][c])
            for v in range(a, m):
                for c in range(m):
                    wrong.append(f.var("e", v, c))      # colour c of S in both or neither
                    f.add(-wrong[-1], -L[v][c], M[c])
                    f.add(-wrong[-1], L[v][c], -M[c])
            f.add(*wrong)
            assert not f.solve(), ("outside, conclusions", m, a)
    print("  outside: exactly three neighbours, and the stated lists, for clique orders 5 to 8")


def tips():
    for c in range(4, 7):
        for t in range(2, 9 - c):
            s = c + t
            f = Formula()
            C = [[f.var("C", i, x) for x in COL] for i in range(c)]
            P = [[f.var("P", j, x) for x in COL] for j in range(t)]
            for L in C:
                f.at_least(L, s - 2)
            for L in P:
                f.at_least(L, c - 1)
            for r in range(1, t + 1):
                for T in itertools.combinations(COL, r):
                    hit = []
                    for j in range(t):
                        h = f.var("hit", T, j)
                        for x in T:
                            f.add(-P[j][x], h)
                        hit.append(h)
                    hall_fails(f, ("T", T), [[None if x in T else L[x] for x in COL] for L in C], hit)
            if (c, t) == (4, 4):
                assert not f.solve(), "core 4 with four tips should be impossible"
                continue
            assert f.solve()
            wrong = [f.var("d", i, x) for i in range(1, c) for x in COL]
            for i in range(1, c):
                for x in COL:
                    f.add(-f.var("d", i, x), C[0][x], C[i][x])
                    f.add(-f.var("d", i, x), -C[0][x], -C[i][x])
            wrong.append(f.var("long"))
            f.at_least(C[0], s - 1, [f.var("long")])
            f.add(*wrong)
            assert not f.solve(), ("tips", c, t)
    print("  tips: identical core lists of size s - 2, and (4,4) impossible")


def fourreps():
    pairs = list(itertools.combinations(COL, 2))
    for split in ((2, 2), (3, 1)):
        f = Formula()
        L = {v: [f.var("L", v, x) for x in COL] for v in
             ["t0", "t1", "t2", "i0", "i1", "k0", "k1", "r0", "r1", "r2", "r3"]}
        sees = ["i"] * split[0] + ["k"] * split[1]
        for v in ("t0", "t1", "t2"):
            f.at_least(L[v], 5)
        for v in ("i0", "i1"):
            f.at_least(L[v], 2 + split[0])
        for v in ("k0", "k1"):
            f.at_least(L[v], 2 + split[1])
        for j in range(4):
            f.at_least(L[f"r{j}"], 4)
        # colours are interchangeable: let r0 have colours 0..3
        for x in range(4):
            f.add(L["r0"][x])
        for A in itertools.combinations(COL, 3):
            for p in itertools.permutations(A):
                f.add(*[-L[f"t{i}"][p[i]] for i in range(3)], f.var("T", A))
        for B in pairs:
            for e in "ik":
                for x, y in (B, B[::-1]):
                    f.add(-L[e + "0"][x], -L[e + "1"][y], f.var("Q", e, B))
        for S in itertools.combinations(COL, 5):
            for j in range(4):
                for x in COL:
                    if x not in S:
                        f.add(-f.var("blocked", j, S), -L[f"r{j}"][x])
        for A in itertools.combinations(COL, 3):
            for B in pairs:
                for K in pairs:
                    if set(B) & set(K):
                        continue
                    lits = [-f.var("T", A), -f.var("Q", "i", B), -f.var("Q", "k", K)]
                    for j in range(4):
                        S = set(A) | set(B if sees[j] == "i" else K)
                        # a blocked list lies inside S; pad S to five colours
                        for F in itertools.combinations(COL, 5):
                            if S <= set(F):
                                if len(S) == 5:
                                    lits.append(f.var("blocked", j, F))
                        if len(S) < 5:
                            small = f.var("inside", j, tuple(sorted(S)))
                            for x in COL:
                                if x not in S:
                                    f.add(-small, -L[f"r{j}"][x])
                            lits.append(small)
                    f.add(*lits)
        assert not f.solve(), ("fourreps", split)
    print("  fourreps: always colourable, for both splits of the four representatives")


# ------------------------------------------------------- larger critical graphs
# The 5-critical graphs with all degrees 4 or 5, l - h <= 2 and a clique-union high
# graph on at most 13 vertices, from bk_critical5 --list: these two, and two of
# order 13 that are compositions of the first one with K5.
SEEDS = ["HQjUjqm", "IQhTVPUn?"]


def grow(limit=22):
    """Ore compositions of the seeds with each other, with K5 and with the 5-Ore
    graphs of Lemma 6.3. A composition of critical graphs is critical, and the
    potential 9n - 4m of two factors adds up to five more than that of the
    composition, so K5 and the 5-Ore graphs leave l - h unchanged."""
    ores = [nx.complete_graph(5)] + [G for _, G in listed_forms()]
    seen, pool = {}, {}
    for line in SEEDS:
        G = nx.from_graph6_bytes(line.encode())
        if _new(G, seen):
            pool.setdefault(G.number_of_nodes(), []).append(G)
    for n in range(9, limit + 1):
        for M in pool.get(n, []):
            print(nx.to_graph6_bytes(M, header=False).decode().strip(), flush=True)
            for N in ores + [X for k in list(pool) if k <= n for X in pool[k]]:
                if n + N.number_of_nodes() - 1 > limit:
                    continue
                for A, B in ((M, N), (N, M)):
                    for G in compositions(A, B):
                        if cluster(high_graph(G)) and _new(G, seen):
                            pool.setdefault(G.number_of_nodes(), []).append(G)


def edge_lists(o, key=""):
    """Every list of integer pairs inside a JSON value that looks like an edge list."""
    if isinstance(o, dict):
        for k, v in o.items():
            yield from edge_lists(v, k.lower())
    elif isinstance(o, list) and o:
        pairs = all(isinstance(e, list) and len(e) == 2 and all(isinstance(x, int) for x in e) for e in o)
        if pairs and ("edge" in key or len(o) >= 20):
            yield o
        elif not pairs:
            for v in o:
                if isinstance(v, (dict, list)):
                    yield from edge_lists(v)


def stored():
    """Colour every stored graph with maximum degree D >= 9 with max(omega, D - 1) colours.
    Left out: the compressed journals of old searches, and graphs with over 400 vertices."""
    import gzip
    import json
    import pathlib
    import subprocess
    from collections import Counter

    from pysat.solvers import Cadical153
    root = pathlib.Path(__file__).resolve().parents[2]
    names = subprocess.run(["git", "-C", root, "ls-files"], capture_output=True, text=True, check=True).stdout.split("\n")
    seen, tally, bad = set(), Counter(), 0
    for name in names:
        if not name.endswith((".json", ".jsonl", ".jsonl.gz")) or (name.startswith("validation/S0") and name.endswith(".gz")):
            continue
        text = gzip.open(root / name, "rt").read() if name.endswith(".gz") else (root / name).read_text(encoding="utf-8")
        try:
            values = [json.loads(line) for line in text.split("\n") if line.strip()] if "jsonl" in name else [json.loads(text)]
        except ValueError:
            tally["files that are not JSON"] += 1
            continue
        for edges in edge_lists(values):
            E = frozenset((min(e), max(e)) for e in edges if e[0] != e[1])
            if E in seen or len(E) < 20:
                continue
            seen.add(E)
            G = nx.Graph(list(E))
            D = max(d for _, d in G.degree)
            if D < 9 or len(G) > 400:
                tally["left out: maximum degree below 9" if D < 9 else "left out: over 400 vertices"] += 1
                continue
            used = max(nx.greedy_color(G, strategy="DSATUR").values()) + 1
            if used > D - 1:
                clique = max(nx.find_cliques(G), key=len)
                k = max(len(clique), D - 1)
                var = {v: i * k + 1 for i, v in enumerate(G)}
                with Cadical153() as sat:
                    for v in G:
                        sat.add_clause([var[v] + c for c in range(k)])
                    for a, b in G.edges:
                        for c in range(k):
                            sat.add_clause([-var[a] - c, -var[b] - c])
                    for c, v in enumerate(clique):
                        sat.add_clause([var[v] + c])
                    if not sat.solve():
                        bad += 1
                        print("  COUNTEREXAMPLE", name, len(G), len(E), D, len(clique))
            tally["coloured"] += 1
    print(f"  {len(seen)} distinct edge sets: {dict(tally)}; counterexamples: {bad}")
    assert not bad


def main(argv):
    modes = {"ore": ore, "pack": pack, "lists": lambda: (outside(), tips(), fourreps())}
    if argv[1:2] == ["grow"]:
        return grow(*map(int, argv[2:3]))
    if argv[1:] == ["stored"]:
        return stored()
    if len(argv) != 2 or argv[1] not in (*modes, "all"):
        raise SystemExit(__doc__)
    for name in modes if argv[1] == "all" else [argv[1]]:
        print(name)
        modes[name]()
    print("OK")


if __name__ == "__main__":
    main(sys.argv)
