"""Every biplanar graph on at most 18 vertices is 9-colourable: the finite checks.

The hand proof is in CLOSED_WINDOWS.md. A 10-critical biplanar G on n <= 18 vertices is K_a v F with F
k-critical, k = 10 - a, h = n - a vertices, K_{k-1}-free and with a connected complement. Modes:

  types     the join types within the Euler budget, and for each window the (k-1)-critical graphs J that
            F - T can contain for an independent triple T, with the slack the edge count leaves
  lists     Lemma 2: four vertices outside T and J, total excess at most 3, can always be coloured
  thirteen  Lemma 3: the 7-critical graphs on 13 vertices with at most 42 edges and independence number 2
  triple    Lemma 4: such a graph plus an independent triple is never 8-critical within the budget
  alpha2 [OUTDIR]   the graphs F on 17 vertices with independence number 2; writes K_1 v F as solver inputs
  all       everything (about two minutes)

Needs networkx and numpy. No solver and no graph generator is called.
"""
import itertools
import json
import sys
from fractions import Fraction
from math import ceil, comb
from pathlib import Path

import networkx as nx
import numpy as np

HERE = Path(__file__).resolve().parent


# ---- edge counts ----------------------------------------------------------------------------------

def fewest_edges(k, n):
    """Fewest edges of a k-critical graph on n vertices with a connected complement, or None if there is
    none: such a graph has n >= 2k - 1 (Gallai). k = 3: odd cycles; k >= 4: Kostochka-Yancey."""
    if n < 2 * k - 1 or (k == 3 and n % 2 == 0):
        return None
    return n if k == 3 else ceil(Fraction((k + 1) * (k - 2) * n - k * (k - 3), 2 * (k - 1)))


def critical_types(k, nmax):
    """(n, fewest edges, name, number of non-trivial factors) for the k-critical graphs on at most nmax
    vertices: joins of a K_b and critical graphs with connected complement. K_k itself is left out."""
    out = []

    def extend(b, least, factors):
        if factors:
            n = b + sum(f[1] for f in factors)
            e = comb(b, 2) + b * (n - b) + sum(f[2] for f in factors)
            e += sum(f[1] * g[1] for f, g in itertools.combinations(factors, 2))
            out.append((n, e, " v ".join(([f"K{b}"] if b else []) + [f"{c}-critical/{m}" for c, m, _ in factors]), len(factors)))
        for c in range(least, b + 1):
            for m in range(2 * c - 1, nmax + 1):
                e = fewest_edges(c, m)
                if e is not None and b - c + sum(f[1] for f in factors) + m <= nmax:
                    extend(b - c, c, factors + [(c, m, e)])

    extend(k, 3, [])
    return out


def types():
    windows = []
    for n, e, name, r in sorted(set(critical_types(10, 18))):
        if e <= 6 * n - 12:
            print(f"n = {n}: {name}, at least {e} of {6 * n - 12} edges")
            assert r == 1
            a = int(name[1:name.index(" ")]) if name[0] == "K" else 0
            windows.append((a, 10 - a, n - a, 6 * n - 12 - a * (n - a) - comb(a, 2)))
    assert [w[:3] for w in sorted(windows)] == [(1, 9, 17), (2, 8, 15), (2, 8, 16), (3, 7, 13), (3, 7, 14), (3, 7, 15)]
    left = []
    for a, k, h, cap in sorted(windows):
        dense = ceil(Fraction(h * (h - 1 - (k - 2)), 2)) if h == 2 * k - 1 else None
        print(f"a = {a}: F {k}-critical on {h} vertices, at most {cap} edges;",
              f"independence number 2 needs {dense}" if dense else "independence number at least 3")
        for m, e, name, _ in sorted(critical_types(k - 1, h - 3)):
            r = h - 3 - m
            low = e + 3 * (k - 1) + r * (k - 4) - comb(r, 2)
            if low <= cap:
                left.append((k, h, name, r, cap - low))
                print(f"    J = {name}, {r} vertices left over: at least {low} edges, slack {cap - low}")
    assert left == [(9, 17, "K5 v 3-critical/5", 4, 1), (9, 17, "K1 v 7-critical/13", 0, 1), (8, 16, "K4 v 3-critical/5", 4, 1),
                    (8, 16, "7-critical/13", 0, 1), (7, 15, "K3 v 3-critical/5", 4, 1)], left


# ---- Lemma 2 --------------------------------------------------------------------------------------

def lists():
    """Vertex v of R has at least 4 - need[v] colours, need[v] = (missing edges to T) + (missing edges in R)
    + (degree above k - 1). For every pattern of total excess at most 3, look for an order of R in which
    each vertex has more colours than earlier neighbours."""
    pairs, patterns = list(itertools.combinations(range(4), 2)), 0
    for z in range(4):
        for missing in itertools.combinations(pairs, z):
            for more in itertools.product(range(4 - z), repeat=4):
                if sum(more) > 3 - z:
                    continue
                size = [4 - more[v] - sum(v in p for p in missing) for v in range(4)]
                assert any(all(size[v] > sum(tuple(sorted((u, v))) not in missing for u in order[:i])
                               for i, v in enumerate(order)) for order in itertools.permutations(range(4))), (missing, more)
                patterns += 1
    print(f"Lemma 2: all {patterns} patterns have a greedy order")


# ---- graphs with independence number 2: complements of triangle-free graphs ----------------------------

def invariant(G):
    """Equal for isomorphic graphs: the sorted degrees of each vertex, its neighbours and theirs."""
    label = dict(G.degree)
    for _ in range(2):
        label = {v: (label[v], tuple(sorted(label[u] for u in G[v]))) for v in G}
    return tuple(sorted(label.values()))


def independent_sets(H, vertices, size):
    if size == 0:
        yield []
        return
    for i, v in enumerate(vertices[:len(vertices) - size + 1]):
        for rest in independent_sets(H, [u for u in vertices[i + 1:] if not H.has_edge(u, v)], size - 1):
            yield [v] + rest


def triangle_free(n, least, top, alpha=99):
    """All triangle-free graphs on n vertices with at least `least` edges, maximum degree at most top and
    no independent set larger than alpha.
    A vertex of least degree has degree at most 2e/n, so deleting it leaves at least
    least - floor(2 least / n) edges. The new vertex is one of least degree: with d neighbours, it is
    joined to every vertex that had fewer than d."""
    if n == 1:
        return [nx.empty_graph(1)] if least <= 0 else []
    found = {}
    for H in triangle_free(n - 1, least - 2 * max(least, 0) // n, top, alpha):
        e, free = H.number_of_edges(), [v for v in H if H.degree(v) < top]
        for d in range(max(0, least - e), min(top, 1 + min(x for _, x in H.degree)) + 1):
            must = [v for v in H if H.degree(v) < d]
            others = [v for v in free if v not in must and not any(H.has_edge(u, v) for u in must)]
            if len(must) > d or any(H.has_edge(a, b) for a, b in itertools.combinations(must, 2)):
                continue
            for more in independent_sets(H, others, d - len(must)):
                G = H.copy()
                G.add_node(n - 1)
                G.add_edges_from((n - 1, v) for v in must + more)
                if n > alpha and max(len(q) for q in nx.find_cliques(nx.complement(G))) > alpha:
                    continue
                bucket = found.setdefault(invariant(G), [])
                if not any(nx.is_isomorphic(G, X) for X in bucket):
                    bucket.append(G)
    return [G for bucket in found.values() for G in bucket]


def colourings(G, k):
    """All partitions of V(G) = {0..n-1} into at most k independent sets, as rows of class numbers."""
    n, rows, col = len(G), [], []

    def place(v, used):
        if v == n:
            rows.append(tuple(col))
            return
        taken = {col[u] for u in G[v] if u < v}
        for c in range(min(used + 1, k)):
            if c not in taken:
                col.append(c)
                place(v + 1, max(used, c + 1))
                col.pop()

    place(0, 0)
    return rows


def colourable(G, k):
    order = sorted(G, key=lambda v: -G.degree(v))
    clique = max(nx.find_cliques(G), key=len)
    order = list(clique) + [v for v in order if v not in clique]
    col = {}

    def place(i, used):
        if i == len(order):
            return True
        v = order[i]
        taken = {col[u] for u in G[v] if u in col}
        for c in range(min(used + 1, k)):
            if c not in taken:
                col[v] = c
                if place(i + 1, max(used, c + 1)):
                    return True
                del col[v]
        return False

    return place(0, 0)


def critical(G, k):
    if colourable(G, k - 1):
        return False
    for e in list(G.edges):
        G.remove_edge(*e)
        ok = colourable(G, k - 1)
        G.add_edge(*e)
        if not ok:
            return False
    return True


def ore(s):
    """Ore composition of two K_7: K_7 minus the edge 01 on 0..6, and K_7 on 7..12 plus a vertex split
    between 0 (s neighbours) and 1 (6 - s neighbours)."""
    G = nx.Graph(itertools.combinations(range(7), 2))
    G.remove_edge(0, 1)
    G.add_edges_from(itertools.combinations(range(7, 13), 2))
    G.add_edges_from((0 if v < 7 + s else 1, v) for v in range(7, 13))
    return G


def stored_window(edges):
    for E in json.loads((HERE / "window-7-critical-13" / "window-graphs.json").read_text()):
        if len(E) == edges:
            return nx.convert_node_labels_to_integers(nx.Graph([tuple(e) for e in E]))


def thirteen():
    """Independence number 2 and minimum degree 6: the complement is triangle-free with maximum degree at
    most 6 and at least 78 - 42 = 36 edges."""
    known = [(f"7-Ore graph, split {s} | {6 - s}", ore(s)) for s in (1, 2, 3)] + [("the stored 42-edge window graph", stored_window(42))]
    dense, found = triangle_free(13, 36, 6), []
    for H in dense:
        F = nx.complement(H)
        if critical(F, 7):
            names = [name for name, K in known if K.number_of_edges() == F.number_of_edges() and nx.is_isomorphic(F, K)]
            assert len(names) == 1
            found += names
    print(f"Lemma 3: {len(dense)} dense triangle-free graphs on 13 vertices; complements that are 7-critical:", "; ".join(sorted(found)))
    assert sorted(found) == sorted(name for name, _ in known)


# ---- Lemma 4 --------------------------------------------------------------------------------------

def triple():
    """B = F[V(J)] has 13 vertices and 41 or 42 edges: J, or J plus an edge. A vertex t of T spoils a
    7-class partition of B when N(t) meets all 7 classes. N(t) has 7 vertices (8 for one t if B has 41
    edges) and contains no K_6. Three such sets never spoil every partition."""
    bases = [(f"7-Ore {s} | {6 - s}", ore(s)) for s in (1, 2, 3)]
    for name, J in list(bases):
        kinds = []
        for e in nx.non_edges(J):
            B = J.copy()
            B.add_edge(*e)
            if not any(nx.is_isomorphic(B, X) for X in kinds):
                kinds.append(B)
                bases.append((name + " plus an edge", B))
    bases.append(("42-edge window graph", stored_window(42)))
    worst = Fraction(0)
    for name, B in bases:
        rows = np.array(colourings(B, 7), dtype=np.int64)
        assert len(rows) and (rows.max(axis=1) == 6).all()
        bit = 1 << rows
        cliques = [set(q) for q in itertools.combinations(range(13), 6) if all(B.has_edge(u, v) for u, v in itertools.combinations(q, 2))]
        best = {}
        for size in ((7, 8) if B.number_of_edges() == 41 else (7,)):
            best[size] = max(int((np.bitwise_or.reduce(bit[:, N], axis=1) == 127).sum())
                             for N in itertools.combinations(range(13), size) if not any(q <= set(N) for q in cliques))
        total = 2 * best[7] + max(best.values())
        assert total < len(rows)
        worst = max(worst, Fraction(total, len(rows)))
        print(f"    {name}: {len(rows)} partitions; most spoiled by one vertex {best}; by three at most {total}")
    print(f"Lemma 4: {len(bases)} base graphs, at most a share {float(worst):.3f} of the partitions is spoiled")


# ---- independence number 2 on 17 vertices ---------------------------------------------------------

def alpha2(outdir=None):
    """F has at most 79 edges and no K_8, so its complement is triangle-free with at least 57 edges,
    maximum degree at most 7 and independence number at most 7."""
    kept = triangle_free(17, 57, 7, 7)
    print(f"{len(kept)} such complements; edges of F:", sorted(136 - H.number_of_edges() for H in kept))
    assert len(kept) == 4
    stored = [nx.Graph([tuple(e) for e in json.loads(p.read_text())["edges"]]) for p in sorted((HERE / "alpha2-17").glob("*.json"))]
    joins = []
    for H in kept:
        G = nx.complement(H)
        G.add_edges_from((17, v) for v in range(17))
        joins.append(G)
    if stored:
        assert len(stored) == 4 and all(sum(nx.is_isomorphic(G, X) for X in stored) == 1 for G in joins)
        print("the four joins K_1 v F are the four stored solver inputs in alpha2-17/")
    if outdir:
        Path(outdir).mkdir(parents=True, exist_ok=True)
        for i, G in enumerate(sorted(joins, key=lambda G: (G.number_of_edges(), invariant(G))), 1):
            json.dump({"num_vertices": 18, "edges": sorted(sorted(e) for e in G.edges)}, open(Path(outdir) / f"K1-join-{i}.json", "w"))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    run = {"types": types, "lists": lists, "thirteen": thirteen, "triple": triple, "alpha2": alpha2}
    if mode == "all":
        for f in run.values():
            f()
    else:
        run[mode](*sys.argv[2:])
