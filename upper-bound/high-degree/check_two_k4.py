"""The finite steps in the proof of Theorem 11 of FOUR_HIGH_VERTICES.md: eight high vertices.

    python3 check_two_k4.py            ten graphs on 24 vertices are not biplanar (about two minutes of processor time)
    python3 check_two_k4.py control    the same test on graphs that are biplanar: it must find a split
    python3 check_two_k4.py types      steps 5 and 6 of the proof, by going through all cases
    python3 check_two_k4.py eight      the graphs on eight vertices that are 4-colourable only with two vertices of each colour

Needs networkx and python-sat, and numpy for "eight".

The graphs.  A and B are disjoint K4s, and a is a vertex of A.  Q1 and Q2 are disjoint K8s.  Q_i has a part Y_i of 4 or 5
vertices and a part Z_i with the others.  Y_i is joined to A - a, and all of it except g_i vertices is joined to a as well.  The
g_1 exceptional vertices of Q1 are joined to the g_2 exceptional ones of Q2.  Z_i is joined to all of B.  Here g_i is 1 or 2.

The test.  Two planar layers on n vertices have at most 6n - 12 edges, and every planar graph is part of a triangulation of the
sphere on the same vertices.  So a graph with 6n - 12 edges is biplanar if and only if it is the union of two disjoint
triangulations.  With 6n - 13 edges, one layer, say layer 2, lacks a single edge.  We go through all pairs of vertices for this
extra edge, up to exchanging vertices with the same neighbours.  The extra edge may join vertices that are already adjacent in
layer 1.

For each case there is one variable for every edge of the graph (is it in layer 1?) and one for every possible triangular face
of each layer.  The clauses say:
  - each layer has 3n - 6 edges, and every vertex is in both layers;
  - the sides of a face belong to its layer, and every edge of a layer is in exactly two faces of the layer;
  - the faces around a vertex form a single cycle, and each layer is connected.  These are added when a solution violates them.
By Euler's formula such a layer is a triangulated sphere.  Among solutions that differ by exchanging two vertices with the same
neighbours, or the layers, we look for the first one.
"""
import itertools
import multiprocessing
import random
import sys
import time

import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153


def same_neighbours(G, a, b):
    return set(G[a]) - {b} == set(G[b]) - {a}


def tight_split(G, extra=None):
    """Two layers of G, or None.  G and the extra edge, which lies in layer 2, have 6n - 12 edges together."""
    V, E, n = sorted(G), sorted(tuple(sorted(e)) for e in G.edges), len(G)
    extra = tuple(sorted(extra)) if extra else None
    assert len(E) + (extra is not None) == 6 * n - 12
    number = {e: i + 1 for i, e in enumerate(E)}
    number.update({e[::-1]: i for e, i in list(number.items())})
    top, solver = len(E), Cadical153()

    def member(i, u, v):
        """The literal "uv is in layer i".  True if this is certain, None if it is impossible."""
        if i == 2 and extra in ((u, v), (v, u)):
            return True
        x = number.get((u, v))
        return x if x is None or i == 1 else -x

    def add(*literals):
        if True not in [x is True for x in literals]:
            solver.add_clause(list(literals))

    if extra in number:
        add(number[extra])                                                  # the edge itself is in layer 1, its copy in layer 2
    face = {1: {}, 2: {}}
    for i in (1, 2):
        around = {}
        for t in itertools.combinations(V, 3):
            sides = [member(i, *e) for e in itertools.combinations(t, 2)]
            if None not in sides:
                top += 1
                face[i][t] = top
                for e, x in zip(itertools.combinations(t, 2), sides):
                    around.setdefault(e, []).append(top)
                    add(-top, x)
        for e in itertools.combinations(V, 2):
            x = member(i, *e)
            if x is not None:
                outside, faces = [] if x is True else [-x], around.get(e, [])
                for three in itertools.combinations(faces, 3):
                    add(*(-f for f in three))
                for f in [None] + faces:                                    # at least two faces if the edge is in the layer
                    solver.add_clause(outside + [g for g in faces if g != f])
        for v in V:
            add(*(x for w in V if w != v for x in [member(i, v, w)] if x is not None))
        bound = 3 * n - 6 - (i == 2 and extra is not None)
        card = CardEnc.equals([number[e] if i == 1 else -number[e] for e in E], bound, top_id=top, encoding=EncType.seqcounter)
        top = max(top, card.nv)
        for clause in card.clauses:
            solver.add_clause(clause)
    if extra is None:
        add(-1)
    for a, b in itertools.combinations([v for v in V if v not in (extra or ())], 2):
        if not same_neighbours(G, a, b):
            continue
        swap, same = {a: b, b: a}, None
        for u, v in E:                                                      # the solution is at most its image, false < true
            x, y = number[u, v], number[swap.get(u, u), swap.get(v, v)]
            if x != y:
                pre = [] if same is None else [-same]
                add(*pre, -x, y)
                top += 1
                add(*pre, top, x, y)
                add(*pre, top, -x, -y)
                same = top
    while solver.solve():
        model = {x for x in solver.get_model() if x > 0}
        done = True
        for i in (1, 2):
            faces = [t for t, f in face[i].items() if f in model]
            for v in V:
                link = nx.Graph([tuple(w for w in t if w != v) for t in faces if v in t])
                cycles = list(nx.connected_components(link))
                for part in cycles if len(cycles) > 1 else []:
                    wheel = [-face[i][tuple(sorted((v, *e)))] for e in link.subgraph(part).edges]
                    for w in V:                                             # with this wheel, v has no further neighbour
                        if w != v and w not in part and member(i, v, w) is not None:
                            solver.add_clause(wheel + ([] if member(i, v, w) is True else [-member(i, v, w)]))
                            done = False
            parts = list(nx.connected_components(nx.Graph([e for t in faces for e in itertools.combinations(t, 2)])))
            if len(parts) > 1:
                add(*(x for u in parts[0] for w in V if w not in parts[0] for x in [member(i, u, w)] if x is not None))
                done = False
        if done:
            layers = [[e for e in E if (number[e] in model) == (i == 1)] for i in (1, 2)]
            assert all(nx.check_planarity(nx.Graph(x))[0] for x in layers)
            return layers
    return None


def two_near_chains(y1, y2, g1, g2):
    A, B, Q1, Q2 = range(4), range(4, 8), range(8, 16), range(16, 24)
    G = nx.Graph(e for S in (A, B, Q1, Q2) for e in itertools.combinations(S, 2))
    for Q, y, g in ((Q1, y1, g1), (Q2, y2, g2)):
        G.add_edges_from((q, x) for q in Q[:y] for x in A if x or q not in Q[:g])          # a is vertex 0
        G.add_edges_from((q, x) for q in Q[y:] for x in B)
    G.add_edges_from(itertools.product(Q1[:g1], Q2[:g2]))
    return G


def ten_graphs():
    graphs = {}
    for shape in itertools.product((4, 5), (4, 5), (1, 2), (1, 2)):
        G = two_near_chains(*shape)
        if not any(nx.is_isomorphic(G, H) for H in graphs.values()):
            graphs[shape] = G
    assert len(graphs) == 10
    return graphs


def extra_edges(G):
    """All pairs of vertices, up to exchanging vertices with the same neighbours."""
    classes = []
    for v in sorted(G):
        for c in classes:
            if same_neighbours(G, v, c[0]):
                c.append(v)
                break
        else:
            classes.append([v])
    return [(c[0], c[1]) for c in classes if len(c) > 1] + [(c[0], d[0]) for c, d in itertools.combinations(classes, 2)]


def case(job):
    shape, extra = job
    return shape, tight_split(two_near_chains(*shape), extra) is None


def check_ten_graphs():
    jobs, start = [], time.time()
    for shape, G in ten_graphs().items():
        spare = 6 * len(G) - 12 - G.number_of_edges()
        assert spare in (0, 1)
        jobs += [(shape, extra) for extra in (extra_edges(G) if spare else [None])]
    random.Random(1).shuffle(jobs)
    with multiprocessing.Pool() as pool:
        results = pool.map(case, jobs, chunksize=1)
    for shape in ten_graphs():
        mine = [ok for s, ok in results if s == shape]
        print("|Y1| = {}, |Y2| = {}, g1 = {}, g2 = {}: ".format(*shape)
              + (f"not biplanar ({len(mine)} cases)" if all(mine) else "FAILED, there is a split"))
    print(f"{len(jobs)} cases, {time.time() - start:.0f} s")
    return all(ok for _, ok in results)


# ---------------------------------------------------------------- steps 5 and 6 of the proof

def check_types():
    """Goes through all sets T1 and T2 that satisfy the conditions of step 5, and confirms what step 6 says about them.

    A type is a pair (alpha, beta) of nonempty sets, the vertices of A and of B that a vertex q misses.  It has 3, 4 or 5
    neighbours in H.  Its cells are the nonadjacent pairs in alpha x beta, as a 16-bit number."""
    cell = {(r, c): 1 << 4 * r + c for r in range(4) for c in range(4)}
    subsets = [s for k in range(1, 5) for s in itertools.combinations(range(4), k)]
    for t in (0, 1):
        joined = cell[0, 0] if t else 0                                     # the pair of A x B that is adjacent if t = 1
        perms = [sum(cell[r, p[r]] for r in range(4)) for p in itertools.permutations(range(4)) if not (t and p[0] == 0)]
        types = [(8 - len(a) - len(b), a, b, sum(cell[r, c] for r in a for c in b) & ~joined)
                 for a in subsets for b in subsets if 3 <= len(a) + len(b) <= 5]

        def allowed(R1, R2):
            """Every bijection misses R1, or misses R2, or meets both in the same single cell."""
            return all(not p & R1 or not p & R2 or p & R1 == p & R2 and (p & R1).bit_count() == 1 for p in perms)

        def extend(own, other, done):
            """All ways to add types to own so that the conditions stay true.  Two vertices with a common cell are adjacent,
            and a vertex with h neighbours in H has at most 5 - h neighbours in the other K8."""
            yield own
            if len(own) < 8:
                for i in range(done, len(types)):
                    q = types[i]
                    if (sum(bool(q[3] & y[3]) for y in other) <= 5 - q[0]
                            and all(sum(bool(y[3] & x[3]) for x in own + [q]) <= 5 - y[0] for y in other)
                            and allowed(union(own + [q]), union(other))):
                        yield from extend(own + [q], other, i)

        def union(own):
            cells = 0
            for q in own:
                cells |= q[3]
            return cells
        count = 0
        for x in types:
            if x[0] != 3:                                                   # some vertex has only three neighbours in H
                continue
            for T2 in extend([], [x], 0):
                for T1 in extend([x], T2, 0) if T2 else ():
                    edges = sum(bool(q[3] & y[3]) for q in T1 for y in T2)
                    if sum(q[0] - 4 for q in T1 + T2) + edges <= -t and any(p & union(T1) and p & union(T2) for p in perms):
                        count += 1
                        assert len(T1) <= 2 and len(T2) <= 2 and edges == len(T1) * len(T2)
                        assert any(len(s) == 1 and all(q[side] == s for q in T1 + T2) for side in (1, 2) for s in [x[side]])
        print(f"types, {t} edges between A and B: {count} pairs of sets satisfy the conditions; all have the form in step 6")


# ---------------------------------------------------------------- the graphs H on eight vertices

def check_eight():
    """All graphs H on eight vertices that are 4-colourable, but only with two vertices of each colour."""
    import numpy as np
    pairs = [(u, v) for u, v in itertools.combinations(range(8), 2) if u // 2 != v // 2]    # the classes are 01, 23, 45, 67
    index = {frozenset(p): i for i, p in enumerate(pairs)}
    # In every partition into four classes, one of them with at most one vertex, some class must contain an edge of H.
    need = {sum(1 << i for i, (u, v) in enumerate(pairs) if colours[u] == colours[v])
            for colours in itertools.product(range(4), repeat=8) if colours.count(3) <= 1}
    H = np.arange(1 << 24, dtype=np.uint32)
    for x in sorted(need, key=int.bit_count):
        if not any(y != x and y & x == y for y in need):
            H = H[H & np.uint32(x) != 0]
    first = np.ones(len(H), dtype=bool)                                     # one from each orbit of the symmetries of the classes
    for order in itertools.permutations(range(4)):
        for turn in itertools.product(range(2), repeat=4):
            p = [2 * order[v // 2] + (v + turn[v // 2]) % 2 for v in range(8)]
            image = np.zeros_like(H)
            for i, (u, v) in enumerate(pairs):
                image |= (H >> np.uint32(i) & 1) << np.uint32(index[frozenset((p[u], p[v]))])
            first &= image >= H
    kinds = {}
    for h in H[first]:
        G = nx.Graph([e for i, e in enumerate(pairs) if h >> i & 1])
        same = kinds.setdefault((G.number_of_edges(), tuple(sorted(d for _, d in G.degree))), [])
        if not any(nx.is_isomorphic(G, F) for F in same):
            same.append(G)
    count = {}
    for (m, _), graphs in kinds.items():
        count[m] = count.get(m, 0) + len(graphs)
    print(f"eight: {sum(count.values())} graphs, by number of edges: {dict(sorted(count.items()))}")


# ---------------------------------------------------------------- control

def disjoint_triangulations(n, rng):
    """Two random triangulations without a common edge, by edge flips."""
    def start():
        p = rng.sample(range(n), n)
        faces = [(p[0], p[1], p[2]), (p[0], p[2], p[1])]
        for v in p[3:]:
            a, b, c = faces.pop(rng.randrange(len(faces)))
            faces += [(a, b, v), (b, c, v), (c, a, v)]
        return {e: w for a, b, c in faces for e, w in (((a, b), c), ((b, c), a), ((c, a), b))}
    T = [start(), start()]
    common = sum(e in T[1] for e in T[0]) // 2
    while common:
        k = rng.randrange(2)
        t, other = T[k], T[1 - k]
        a, b = rng.choice(list(t))
        c, d = t[a, b], t[b, a]
        change = ((c, d) in other) - ((a, b) in other)
        if (c, d) in t or c == d or (change > 0 and rng.random() > 0.05):
            continue
        del t[a, b], t[b, a]
        t.update({(c, a): d, (a, d): c, (d, c): a, (d, b): c, (b, c): d, (c, d): b})
        common += change
    return [nx.Graph(list(t)) for t in T]


def control():
    start = time.time()
    G = nx.complete_multipartite_graph(2, 2, 2, 2, 2, 2)                    # the union of two icosahedra
    assert tight_split(G) is not None
    u, v = next(iter(G.edges))
    G.remove_edge(u, v)
    assert tight_split(G, (u, v)) is not None
    print(f"control: found a split of the complete multipartite graph with six parts of size 2 (12 vertices, 60 edges), with "
          f"and without one edge, {time.time() - start:.0f} s", flush=True)
    rng = random.Random(1)
    for n in (12, 18, 20, 22, 24):
        T1, T2 = disjoint_triangulations(n, rng)
        G = nx.compose(T1, T2)
        assert tight_split(G) is not None
        e = rng.choice(sorted(T2.edges))
        G.remove_edge(*e)
        assert tight_split(G, e) is not None
    print(f"control: found a split of 5 random graphs with 6n - 12 edges, and again after deleting one edge, "
          f"{time.time() - start:.0f} s")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    if what == "control":
        control()
    elif what == "types":
        check_types()
    elif what == "eight":
        check_eight()
    else:
        sys.exit(0 if check_ten_graphs() else 1)
