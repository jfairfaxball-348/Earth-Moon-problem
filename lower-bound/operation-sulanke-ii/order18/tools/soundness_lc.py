#!/usr/bin/env python3
"""Randomised soundness test of facedec3's K9-contraction clauses (m), (n).

Random biplanar graphs that contain K8 together with outside vertices: split K8
into two sphere triangulations on 8 vertices (found by facedec3 itself and
re-checked for planarity), insert m new vertices, each into a random face of
each layer independently, apply random flips to edges with an endpoint outside
the K8, and delete some edges outside the K8.  The indicator assignment of the
triangulation pair must satisfy the whole CNF, (m) and (n) included (the test
fails otherwise).  Lex-leader clauses for closed twins are switched off, as in
soundness_test.py.
"""
import itertools
import os
import random
import sys

import networkx as nx
from pysat.solvers import Cadical153

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facedec3 as F  # noqa: E402
from soundness_test import edges_of  # noqa: E402


def faces_of_triangulation(edges):
    g = nx.Graph(list(edges))
    ok, emb = nx.check_planarity(g)
    assert ok
    faces, seen = set(), set()
    for u, v in emb.edges():
        if (u, v) in seen:
            continue
        f = emb.traverse_face(u, v, mark_half_edges=seen)
        assert len(f) == 3, 'not a triangulation'
        faces.add(frozenset(f))
    return faces


def flips(faces, core, steps, rng):
    faces = set(faces)
    for _ in range(steps):
        u, v = rng.choice(sorted(edges_of(faces)))
        if u in core and v in core:
            continue
        inc = [f for f in faces if u in f and v in f]
        c = next(iter(inc[0] - {u, v}))
        d = next(iter(inc[1] - {u, v}))
        if tuple(sorted((c, d))) in edges_of(faces):
            continue
        faces -= set(inc)
        faces |= {frozenset((u, c, d)), frozenset((v, c, d))}
    return faces


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    r, _, L = F.decide(8, list(itertools.combinations(range(8), 2)), time_limit=60)
    assert r == 'SAT'
    T8 = [faces_of_triangulation(L[i]) for i in (0, 1)]
    core = set(range(8))
    res = {}
    for k in range(trials):
        m = rng.randint(2, 6)
        n = 8 + m
        T = [set(t) for t in T8]
        if rng.random() < 0.5:
            T = T[::-1]
        for x in range(8, n):
            for i in (0, 1):
                a, b, c = sorted(rng.choice(sorted(T[i], key=sorted)))
                T[i].remove(frozenset((a, b, c)))
                T[i] |= {frozenset((x, a, b)), frozenset((x, b, c)), frozenset((x, a, c))}
        T = [flips(t, core, 10 * n, rng) for t in T]
        E = [edges_of(t) for t in T]
        for e in E:
            assert nx.check_planarity(nx.Graph(list(e)))[0] and len(e) == 3 * n - 6
        drop = rng.choice([0.0, 0.05, 0.15])
        G = [e for e in sorted(E[0] | E[1]) if (e[0] in core and e[1] in core) or rng.random() > drop]
        enc = F.Enc(n, G)
        enc.twins = []
        base, _ = enc.base()
        ok_any = False
        for order in ((0, 1), (1, 0)):
            assum = []
            for i in (0, 1):
                Ei, Ti = E[order[i]], T[order[i]]
                for p in enc.pairs:
                    assum.append(enc.E(i, *p) if p in Ei else -enc.E(i, *p))
                for t in enc.triples:
                    assum.append(enc.F(i, *t) if frozenset(t) in Ti else -enc.F(i, *t))
            if not all(tuple(sorted(f)) in enc.tidx for t in T for f in t):
                ok_any = None
                break
            s = Cadical153(bootstrap_with=base)
            ok_any |= s.solve(assumptions=assum)
            s.delete()
        key = ('ok' if ok_any else ('skip' if ok_any is None else 'FAIL'))
        key += ' (m/n active)' if (enc.lc2 or enc.lb2) and enc.s >= F.LEMMA_C_MIN_S else ' (m/n inactive)'
        res[key] = res.get(key, 0) + 1
        if key.startswith('FAIL'):
            print('FAIL at trial', k, n, drop, flush=True)
    print(res)


if __name__ == '__main__':
    main()
