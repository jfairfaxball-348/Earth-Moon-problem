#!/usr/bin/env python3
"""Independent check of a claimed two-page (biplanar) split.

Input JSON: {"n": N, "edges": [...target...], "pages": [E1, E2],
             "rotations": [rot1, rot2]}   (rot_j: {v: [cyclic neighbour list]})
Checks, without trusting any planarity routine:
  * E1 and E2 are disjoint, consist of target edges, and cover the target.
  * each rotation is a permutation of the page neighbourhood at every vertex;
  * face tracing of each rotation system gives V - E + F = 1 + C for every page
    (C = connected components, isolated vertices counted), i.e. genus zero.
A rotation system satisfying Euler's formula is an explicit planar embedding.
Optionally (--networkx) also re-runs NetworkX check_planarity on each page.
If "rotations" is missing they are produced by NetworkX and then verified here.
"""
import json, sys


def components(n, edges):
    p = list(range(n))
    def f(x):
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        p[f(a)] = f(b)
    return len({f(v) for v in range(n)})


def genus_zero(n, edges, rot):
    adj = {v: set() for v in range(n)}
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    for v in range(n):
        r = [int(x) for x in rot.get(v, rot.get(str(v), []))]
        assert len(r) == len(set(r)) and set(r) == adj[v], ('bad rotation at', v)
        rot[v] = r
    pos = {(v, u): i for v in range(n) for i, u in enumerate(rot[v])}
    seen = set(); faces = 0
    for v in range(n):
        for u in rot[v]:
            if (v, u) in seen:
                continue
            faces += 1
            a, b = v, u
            while (a, b) not in seen:
                seen.add((a, b))
                # next dart: at b, the successor of a in b's rotation
                r = rot[b]
                c = r[(pos[(b, a)] + 1) % len(r)]
                a, b = b, c
    E = len(edges)
    C = components(n, edges)
    # each component with an edge satisfies V - E + F = 2 iff it is embedded in
    # the sphere; an isolated vertex has no darts and contributes 1.
    iso = sum(1 for v in range(n) if not adj[v])
    return n - E + faces == 2 * C - iso, (n, E, faces, C)


def main(path, use_nx=False):
    d = json.load(open(path))
    n = d['n']
    T = {tuple(sorted(e)) for e in d['edges']}
    P = [{tuple(sorted(e)) for e in pg} for pg in d['pages']]
    assert not (P[0] & P[1]), 'pages overlap'
    assert P[0] | P[1] == T, 'pages do not cover the target exactly'
    rots = d.get('rotations')
    if rots is None:
        import networkx as nx
        rots = []
        for pg in P:
            G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(pg)
            ok, emb = nx.check_planarity(G)
            assert ok
            rots.append({v: list(emb.neighbors_cw_order(v)) for v in range(n)})
    for j, pg in enumerate(P):
        ok, info = genus_zero(n, sorted(pg), dict(rots[j]))
        print('page', j + 1, 'V,E,F,C =', info, 'genus zero' if ok else 'NOT PLANAR')
        assert ok
    if use_nx:
        import networkx as nx
        for pg in P:
            G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(pg)
            assert nx.check_planarity(G)[0]
        print('NetworkX agrees')
    print('SPLIT VERIFIED:', n, 'vertices,', len(T), 'edges =', len(P[0]), '+', len(P[1]))


if __name__ == '__main__':
    main(sys.argv[1], '--networkx' in sys.argv)
