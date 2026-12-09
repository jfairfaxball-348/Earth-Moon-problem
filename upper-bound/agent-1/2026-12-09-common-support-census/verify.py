"""Exact five- and six-core common-support tests, no outside solver."""
import itertools
import json
from collections import Counter
from pathlib import Path

import networkx as nx


def planar(edges):
    return nx.check_planarity(nx.Graph(edges))[0]


def rejected_with_subdivision(edges):
    """Verify a proposed nonplanar subgraph independently by suppression."""
    G = nx.Graph(edges)
    ok, H = nx.check_planarity(G, counterexample=True)
    if ok:
        return False
    assert set(map(frozenset, H.edges)) <= set(map(frozenset, G.edges))
    assert nx.is_connected(H)
    roots = {v for v, d in H.degree if d != 2}
    small = nx.Graph()
    used = set()
    for a in roots:
        for b in H[a]:
            e = frozenset((a, b))
            if e in used:
                continue
            used.add(e)
            c = a
            while b not in roots:
                d, = set(H[b]) - {c}
                e = frozenset((b, d))
                assert e not in used
                used.add(e)
                c, b = b, d
            assert a != b and not small.has_edge(a, b)
            small.add_edge(a, b)
    assert len(used) == H.number_of_edges()
    if len(small) == 5:
        assert small.number_of_edges() == 10
    else:
        assert len(small) == 6 and all(d == 3 for _, d in small.degree)
        assert nx.is_bipartite(small)
    return True


def components(r, edges):
    G = nx.Graph()
    G.add_nodes_from(range(r))
    G.add_edges_from(edges)
    return [sum(1 << v for v in c) for c in nx.connected_components(G)]


def core_splits(r):
    E = list(itertools.combinations(range(r), 2))
    ix = {e: i for i, e in enumerate(E)}
    P = [[ix[tuple(sorted((f[u], f[v])))] for u, v in E]
         for f in itertools.permutations(range(r))]
    visited = set()
    all_edges = (1 << len(E))-1
    for b in range(all_edges+1):
        if b in visited:
            continue
        J = [j for j in range(len(E)) if b >> j & 1]
        for p in P:
            c = sum(1 << p[j] for j in J)
            visited.update((c, c ^ all_edges))
        first = {E[j] for j in J}
        yield first, set(E)-first


def add_edges(pages, required):
    if not required:
        return True
    options = []
    for e in sorted(required):
        which = [i for i in (0, 1) if not rejected_with_subdivision(pages[i] | {e})]
        if not which:
            return False
        options.append((len(which), e, which))
    _, e, which = min(options)
    for i in which:
        q = list(pages)
        q[i] = q[i] | {e}
        if add_edges(q, required - {e}):
            return True
    return False


def exclude(r, w):
    count = Counter()
    all_spokes = (1 << r)-1
    clique_threshold = 9-r
    for roots in core_splits(r):
        if not all(planar(edges) for edges in roots):
            continue
        count["core splits"] += 1
        rc = list(itertools.product(*(components(r, p) for p in roots)))
        boxes = [sum(1 << i for i, (a, b) in enumerate(rc)
                     if m & a and (m ^ all_spokes) & b) for m in range(all_spokes+1)]

        def visit(pages, masks, forces):
            count["nodes"] += 1
            site = r + len(masks)
            if site == r+w:
                count["bare"] += 1
                assert not add_edges(pages, forces), (r, w, roots, masks, forces)
                return
            for m in range(masks[-1] if masks else 0, all_spokes+1):
                linked = [u for u, t in enumerate(masks, r) if boxes[m] & boxes[t]]
                if any(all(e in forces for e in itertools.combinations(k, 2))
                       for k in itertools.combinations(linked, clique_threshold-1)):
                    continue
                masks_i = (m, all_spokes ^ m)
                Q = [edges | {(u, site) for u in range(r) if d >> u & 1}
                     for edges, d in zip(pages, masks_i)]
                # A quick exact K3,3 test before running both Boolean planarity checks.
                if any((d & a & b).bit_count() >= 3 for i, d in enumerate(masks_i)
                       for a, b in itertools.combinations(
                           (s if i == 0 else s ^ all_spokes for s in masks), 2)):
                    continue
                if all(planar(edges) for edges in Q):
                    visit(Q, masks + [m], forces | {(u, site) for u in linked})
        visit(roots, [], set())
    return [count[k] for k in ("core splits", "nodes", "bare")]


def control():
    J = json.loads(Path(__file__).with_name("k5-four-support-control.json").read_text())
    P = [set(map(tuple, p)) for p in J["pages"]]
    assert not P[0] & P[1] and all(planar(p) for p in P)
    for p, rotation in zip(P, J["rotations"]):
        emb = nx.PlanarEmbedding()
        emb.set_data({i: w for i, w in enumerate(rotation)})
        emb.check_structure()
        assert set(p) == {tuple(sorted(e)) for e in emb.edges}
    E = P[0] | P[1]
    assert set(itertools.combinations(range(5), 2)) <= E
    assert {(u, v) for u in range(5) for v in range(5, 9)} <= E
    for a,b in itertools.combinations(range(5,9), 2):
        routes = []
        for p in P:
            Z = nx.Graph(p).subgraph([*range(5), a, b]).copy()
            Z.add_nodes_from((a,b))
            if Z.has_edge(a,b):
                Z.remove_edge(a,b)
            routes.append(nx.has_path(Z, a, b))
        assert not all(routes) or (a,b) in E
    assert len(E) == 33
    colours = [0,1,2,3,4,5,6,7,5]
    assert all(colours[a] != colours[b] for a,b in E)
    assert len(set(colours)) == 8 and set(itertools.combinations(range(8), 2)) <= E
    print("Native 9/33 with four common sites and no unfulfilled route edges.", flush=True)


if __name__ == "__main__":
    control()
    for r, w, expected in [(6,4,[64,53096,0]), (5,5,[17,89278,1202])]:
        seen = exclude(r,w)
        assert seen == expected, (r,w,seen,expected)
        print(r, w, seen, flush=True)
