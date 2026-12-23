"""A ten-chromatic graph on at most 18 vertices is at least two edges away from biplanar: the finite checks.

The proof is in ONE_MISSING_EDGE.md. A counterexample contains a 10-critical G with n <= 18 vertices and an edge e0
such that G - e0 is biplanar. Then e(G) <= 6n - 11, and G = K_a v F with F k-critical, k = 10 - a, h = n - a. Modes:

  types       the join types within the budget, and the shapes that an independent triple of F can leave
  triples     Lemma 4 with two spare edges: 36 graphs on 13 vertices and every triple of neighbourhoods
  dense       the graphs F with independence number 2 and no K_(k-1), generated again and compared with dense-17.g6
  cores       the graphs F with a K_(k-1), found by attach.cpp (cores-H.g6): criticality by SAT, comparison with the
              earlier searches, and the number of vertices in all (k-1)-cliques
  deletions   every one-edge deletion that could be biplanar has a verdict in verdicts.jsonl, matched as a graph
  sharp       two of the graphs become biplanar when two edges are deleted (two-edges.json)
  all         all of these, one after another; the modes are independent and can run at the same time
  inputs DIR  write the solver inputs named in verdicts.jsonl

Needs networkx, numpy and, for cores, python-sat. The data are in one-missing-edge/.
"""
import hashlib
import itertools
import json
import sys
from collections import Counter
from fractions import Fraction
from math import ceil, comb
from pathlib import Path

import networkx as nx
import numpy as np

from close_windows import colourings, critical_types, fewest_edges, lists, ore, stored_window

HERE = Path(__file__).resolve().parent
DATA = HERE / "one-missing-edge"
CORES = {(6, 11): 29, (7, 13): 43, (7, 14): 46, (8, 15): 60, (8, 16): 64, (9, 17): 80}     # (k, h): most edges of F


# ---- small graphs as lists of neighbour masks ---------------------------------------------------------

def bits(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def masks(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def edges_of(adj):
    return [(u, v) for u in range(len(adj)) for v in bits(adj[u] >> u << u) if u < v]


def from_graph6(line):
    data = [ord(c) - 63 for c in line.strip()]
    n, stream = data[0], [d >> s & 1 for d in data[1:] for s in range(5, -1, -1)]
    return masks(n, (p for p, b in zip(((i, j) for j in range(1, n) for i in range(j)), stream) if b))


def graph6(adj):
    n = len(adj)
    stream = [adj[j] >> i & 1 for j in range(1, n) for i in range(j)]
    stream += [0] * (-len(stream) % 6)
    return chr(63 + n) + "".join(chr(63 + int("".join(map(str, stream[i:i + 6])), 2)) for i in range(0, len(stream), 6))


def canonical(adj):
    """The graph written in an order of its vertices that depends only on its isomorphism class. Colour refinement;
    a cell with more than one vertex is split by trying its vertices, one from each class of twins. Two graphs with
    the same result are isomorphic, whatever the quality of the order."""
    n = len(adj)
    twins = [sum(1 << u for u in range(n) if adj[u] & ~(1 << v) == adj[v] & ~(1 << u)) for v in range(n)]

    def search(cells):
        while True:
            finer = []
            for c in cells:
                parts = {}
                for v in bits(c):
                    key = tuple((adj[v] & d).bit_count() for d in cells) if c & (c - 1) else ()
                    parts[key] = parts.get(key, 0) | 1 << v
                finer += [parts[key] for key in sorted(parts)]
            if len(finer) == len(cells):
                break
            cells = finer
        split = min((c.bit_count(), i) for i, c in enumerate(cells) if c & (c - 1)) if len(cells) < n else None
        if split is None:
            place = {c.bit_length() - 1: i for i, c in enumerate(cells)}
            return tuple(sum(1 << place[u] for u in bits(adj[c.bit_length() - 1])) for c in cells)
        i, best, tried = split[1], (), 0
        for v in bits(cells[i]):
            if not tried & twins[v]:
                tried |= 1 << v
                best = max(best, search(cells[:i] + [1 << v, cells[i] ^ 1 << v] + cells[i + 1:]))
        return best

    return search([(1 << n) - 1])


def cliques(adj, size, inside=None):
    """All cliques of the given size, as masks."""
    def grow(clique, candidates, left):
        if not left:
            yield clique
            return
        while candidates.bit_count() >= left:
            v = candidates.bit_length() - 1
            candidates ^= 1 << v
            yield from grow(clique | 1 << v, candidates & adj[v], left - 1)
    yield from grow(0, (1 << len(adj)) - 1 if inside is None else inside, size)


def complement(adj):
    full = (1 << len(adj)) - 1
    return [full & ~a & ~(1 << v) for v, a in enumerate(adj)]


def join(adj, a):
    """K_a v F, the new vertices last."""
    h = len(adj)
    high = (1 << h + a) - (1 << h)
    return [x | high for x in adj] + [((1 << h + a) - 1) & ~(1 << v) for v in range(h, h + a)]


# ---- edge counts --------------------------------------------------------------------------------------

def types():
    windows = []
    for n, e, name, r in sorted(set(critical_types(10, 18))):
        if e <= 6 * n - 11:
            print(f"n = {n}: {name}, at least {e} of {6 * n - 11} edges")
            assert r == 1
            a = int(name[1:name.index(" ")])
            windows.append((a, 10 - a, n - a, 6 * n - 11 - a * (n - a) - comb(a, 2)))
    windows.sort(reverse=True)
    assert windows == [(7, 3, 5, 5), (4, 6, 11, 29), (3, 7, 15, 49), (3, 7, 14, 46), (3, 7, 13, 43),
                       (2, 8, 16, 64), (2, 8, 15, 60), (1, 9, 17, 80)], windows
    left = []
    for a, k, h, cap in windows[1:]:
        dense = ceil(Fraction(h * (h - 1 - (k - 2)), 2)) if h == 2 * k - 1 else None
        print(f"a = {a}: F {k}-critical on {h} vertices, {fewest_edges(k, h)} to {cap} edges;",
              f"independence number 2 without K_{k - 1} needs {dense}" if dense else "independence number at least 3")
        for m, e, name, _ in sorted(critical_types(k - 1, h - 3)):
            r = h - 3 - m
            low = e + 3 * (k - 1) + r * (k - 4) - comb(r, 2)
            if low <= cap:
                left.append((k, h, name, r, cap - low))
                print(f"    J = {name}, {r} vertices left over: at least {low} edges, slack {cap - low}")
    assert sorted(left) == [(7, 15, "K3 v 3-critical/5", 4, 2), (8, 16, "7-critical/13", 0, 2), (8, 16, "K4 v 3-critical/5", 4, 2),
                            (9, 17, "K1 v 7-critical/13", 0, 2), (9, 17, "K5 v 3-critical/5", 4, 2)], left
    print("outside a (k-1)-clique, F has at least this many edges:",
          {(k, h): comb(k - 1, 2) + (k - 1) * (h - k + 1) - cap for _, k, h, cap in windows[1:]})
    lists()


# ---- Lemma 4 with two spare edges ----------------------------------------------------------------------

def triples():
    """B = F - T has 13 vertices, contains one of the five 7-critical graphs of cores-13.g6 and has no K_7. Every vertex
    of T has 7 or more neighbours in B, no K_6 among them, and e(B) + (degrees above 7) <= 43. A vertex spoils a
    7-class partition of B if it has a neighbour in every class. Three vertices never spoil every partition."""
    bases, layer = {}, core_graphs(7, 13)
    while layer:
        following = []
        for B in layer:
            if any(cliques(B, 7)) or bases.setdefault(canonical(B), B) is not B:
                continue
            if len(edges_of(B)) < 43:
                for u, v in edges_of(complement(B)):
                    C = B[:]
                    C[u] |= 1 << v
                    C[v] |= 1 << u
                    following.append(C)
        layer = following
    print(len(bases), "base graphs; edges", dict(sorted(Counter(len(edges_of(B)) for B in bases.values()).items())))
    assert len(bases) == 36
    worst = Fraction(0)
    for B in bases.values():
        left = 43 - len(edges_of(B))
        rows = np.array(colourings(nx.Graph(edges_of(B)), 7), dtype=np.int64)
        assert (rows.max(axis=1) == 6).all()
        meets, sixes, best = 1 << rows, list(cliques(B, 6)), {}
        for size in range(7, 8 + left):
            best[size] = max(int((np.bitwise_or.reduce(meets[:, N], axis=1) == 127).sum()) for N in itertools.combinations(range(13), size)
                             if all(q & ~sum(1 << v for v in N) for q in sixes))
        total = max(best[7 + x] + best[7 + y] + best[7 + z] for x, y, z in itertools.product(range(left + 1), repeat=3) if x + y + z <= left)
        assert total < len(rows)
        worst = max(worst, Fraction(total, len(rows)))
    print(f"three vertices spoil at most a share {float(worst):.3f} of the partitions")


# ---- independence number 2 ------------------------------------------------------------------------------

def triangle_free(n, least, top, alpha):
    """Triangle-free graphs on n vertices with at least `least` edges, maximum degree at most top and no independent
    set larger than alpha, one per isomorphism class. The last vertex has least degree d <= 2e/n, so the rest
    has at least least - floor(2 least / n) edges, and the last vertex is joined to all vertices of degree below d."""
    if n == 1:
        return [[0]] if least <= 0 else []
    found = {}
    for H in triangle_free(n - 1, least - 2 * max(least, 0) // n, top, alpha):
        degree = [x.bit_count() for x in H]
        e, apart = sum(degree) // 2, complement(H)
        for d in range(max(0, least - e), min(top, 1 + min(degree)) + 1):
            must = sum(1 << v for v in range(n - 1) if degree[v] < d)
            near = 0
            for v in bits(must):
                near |= H[v]
            if must.bit_count() > d or near & must:
                continue
            may = sum(1 << v for v in range(n - 1) if degree[v] < top) & ~must & ~near
            for more in cliques(apart, d - must.bit_count(), may):
                N = must | more
                G = [x | (N >> v & 1) << (n - 1) for v, x in enumerate(H)] + [N]
                if n > alpha and any(cliques(complement(G), alpha + 1)):
                    continue
                found.setdefault(canonical(G), G)
    return list(found.values())


def blow_up():
    """C5[K3]: five triangles in a cyclic order, neighbouring ones joined."""
    return masks(15, [(u, v) for u, v in itertools.combinations(range(15), 2) if (u // 3 - v // 3) % 5 in (0, 1, 4)])


def dense():
    """F has h = 2k - 1 vertices, independence number 2 and no K_(k-1). Its complement is triangle-free with maximum
    degree and independence number at most k - 2, and has at least h(h-1)/2 - cap edges."""
    eight = [complement(H) for H in triangle_free(15, 105 - 60, 6, 6)]
    assert [canonical(F) for F in eight] == [canonical(blow_up())]
    print("k = 8: only C5[K3], with", len(edges_of(eight[0])), "edges")
    nine = {canonical(complement(H)) for H in triangle_free(17, 136 - 80, 7, 7)}
    stored = [from_graph6(line) for line in open(DATA / "dense-17.g6")]
    assert nine == {canonical(F) for F in stored} and len(nine) == len(stored) == 31
    print("k = 9:", len(nine), "graphs, as stored; edges", dict(sorted(Counter(len(edges_of(F)) for F in stored).items())))


# ---- the graphs with a K_(k-1) --------------------------------------------------------------------------

def core_graphs(k, h):
    return [from_graph6(line) for line in open(DATA / f"cores-{h}.g6")]


def common(F, k):
    """The vertices that lie in every (k-1)-clique, as a mask. F has such cliques and no K_k."""
    inside = (1 << len(F)) - 1
    for q in cliques(F, k - 1):
        inside &= q
    return inside


def earlier(folder):
    graphs = [nx.convert_node_labels_to_integers(nx.Graph([tuple(e) for e in E])) for E in json.loads((HERE / folder / "window-graphs.json").read_text())]
    return {canonical(masks(len(G), G.edges)) for G in graphs}


def cores():
    from pysat.solvers import Cadical153

    def colourable(adj, c):
        start = next(itertools.chain(cliques(adj, c), cliques(adj, c - 1)))
        with Cadical153(bootstrap_with=[[v * c + i + 1 for i in range(c)] for v in range(len(adj))]) as s:
            for u, v in edges_of(adj):
                for i in range(c):
                    s.add_clause([-(u * c + i + 1), -(v * c + i + 1)])
            for i, v in enumerate(bits(start)):
                s.add_clause([v * c + i + 1])
            return s.solve()

    forms = {}
    for (k, h), cap in CORES.items():
        graphs, tally = core_graphs(k, h), Counter()
        forms[h] = {canonical(F) for F in graphs}
        assert len(forms[h]) == len(graphs)
        for F in graphs:
            E = edges_of(F)
            assert len(F) == h and len(E) <= cap and any(cliques(F, k - 1)) and not any(cliques(F, k)) and not colourable(F, k - 1)
            for u, v in E:
                F[u] ^= 1 << v
                F[v] ^= 1 << u
                assert colourable(F, k - 1)
                F[u] ^= 1 << v
                F[v] ^= 1 << u
            tally[len(E), common(F, k).bit_count()] += 1
        print(f"k = {k}, h = {h}: {len(graphs)} graphs, all {k}-critical and nonisomorphic;",
              "(edges, vertices in every clique): number", dict(sorted(tally.items())), flush=True)
    assert forms[13] == {canonical(masks(13, J.edges)) for J in [ore(1), ore(2), ore(3), stored_window(42), stored_window(43)]}
    assert forms[14] == earlier("window-7-critical-14") and earlier("window-8-critical-15") < forms[15]
    print("h = 13: three Ore graphs and the two graphs of window-7-critical-13; h = 14: the graphs of window-7-critical-14;",
          "h = 15: all", len(earlier("window-8-critical-15")), "graphs of window-8-critical-15 are among them")


# ---- one-edge deletions ----------------------------------------------------------------------------------

def cycle5():
    return masks(5, [(v, (v + 1) % 5) for v in range(5)])


def wanted():
    """G - e for the graphs G = K_a v F of the proof and every edge e that lies in all K9s of G."""
    for name, a, F in [("K2-C5K3", 2, blow_up())] + [("K1-dense-17", 1, from_graph6(line)) for line in open(DATA / "dense-17.g6")]:
        G = join(F, a)
        assert not any(cliques(G, 9))
        for e in edges_of(G):
            yield name, G, e
    with_clique = [("K7-C5", 3, cycle5())]
    with_clique += [(f"K{10 - k}-cores-{h}", k, F) for k, h in CORES for F in core_graphs(k, h)]
    for name, k, F in with_clique:
        h, G = len(F), join(F, 10 - k)
        apexes = (1 << h + 10 - k) - (1 << h)
        for e in itertools.combinations(bits(common(F, k) | apexes), 2):
            yield name, G, e


def verdicts():
    return [json.loads(line) for line in open(DATA / "verdicts.jsonl")]


def deletions():
    rows, bad = {}, 0
    for row in verdicts():
        adj = from_graph6(row["graph6"])
        text = json.dumps({"num_vertices": len(adj), "edges": edges_of(adj)}, indent=2) + "\n"
        assert hashlib.sha256(text.encode()).hexdigest() == row["graph_sha256"], row["input"]
        bad += not (row["verdict"] == "NOT_BIPLANAR" and row["proof"] == "VERIFIED")
        rows[canonical(adj)] = row
    seen, missing = {}, Counter()
    for name, G, (u, v) in wanted():
        G = G[:]
        G[u] ^= 1 << v
        G[v] ^= 1 << u
        form = canonical(G)
        if form not in rows:
            missing[name] += 1
        seen.setdefault(form, name)
    print(len(rows), "graphs with a verdict;", bad, "without a checked refutation")
    print("deletions needed, up to isomorphism:", dict(Counter(seen.values())), "in all", len(seen), "; missing:", dict(missing))
    assert not missing and not bad


def sharp():
    splits = json.loads((DATA / "two-edges.json").read_text())
    for split, F in zip(splits, [cycle5(), core_graphs(6, 11)[1]], strict=True):
        parts = [[tuple(e) for e in split[key]] for key in ("missing", "layer1", "layer2")]
        assert len(parts[0]) == 2 and sorted(sum(parts, [])) == edges_of(join(F, split["a"]))
        assert all(nx.check_planarity(nx.Graph(part))[0] for part in parts[1:])
        print(f"K{split['a']} v {split['core']}: biplanar without the edges", *parts[0])


def inputs(directory):
    Path(directory).mkdir(parents=True, exist_ok=True)
    for row in verdicts():
        adj = from_graph6(row["graph6"])
        (Path(directory) / row["input"]).write_text(json.dumps({"num_vertices": len(adj), "edges": edges_of(adj)}))


if __name__ == "__main__":
    run = {"types": types, "triples": triples, "dense": dense, "cores": cores, "deletions": deletions, "sharp": sharp}
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode == "all":
        for f in run.values():
            f()
    elif mode == "inputs":
        inputs(sys.argv[2])
    else:
        run[mode]()
