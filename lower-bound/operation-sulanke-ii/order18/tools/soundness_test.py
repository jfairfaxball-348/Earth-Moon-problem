#!/usr/bin/env python3
"""Randomised soundness test of the facedec3 encoding.

Generate random pairs of sphere triangulations (T_0, T_1) on n vertices by
random diagonal flips from a fixed triangulation, take G = T_0 u T_1 minus a
random set of edges, build facedec3's CNF for G, and check that the indicator
assignment of (T_0, T_1) (edges, faces, slack and counter auxiliaries obtained
by unit propagation) satisfies the CNF.  Symmetry-breaking clauses are tested
by trying both layer orders and requiring that one of them is consistent; when
G has closed twins the full lex-max representative is not computed, so such G
are tested with lex-leader clauses switched off (and their satisfiability
with lex-leader is exercised by the positive controls instead).
"""
import itertools
import random
import sys
import os

import networkx as nx
from pysat.solvers import Cadical153

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facedec3 as F  # noqa: E402


def start_triangulation(n):
    """Faces of a triangulation: a double wheel (bipyramid) over a cycle."""
    cyc = list(range(n - 2))
    a, b = n - 2, n - 1
    faces = set()
    for i in range(n - 2):
        u, v = cyc[i], cyc[(i + 1) % (n - 2)]
        faces.add(frozenset((a, u, v)))
        faces.add(frozenset((b, u, v)))
    return faces


def edges_of(faces):
    E = set()
    for f in faces:
        for p in itertools.combinations(sorted(f), 2):
            E.add(p)
    return E


def random_flips(faces, steps, rng):
    faces = set(faces)
    for _ in range(steps):
        E = list(edges_of(faces))
        u, v = rng.choice(E)
        inc = [f for f in faces if u in f and v in f]
        assert len(inc) == 2
        c = next(iter(inc[0] - {u, v}))
        d = next(iter(inc[1] - {u, v}))
        if tuple(sorted((c, d))) in edges_of(faces):
            continue
        faces -= set(inc)
        faces.add(frozenset((u, c, d)))
        faces.add(frozenset((v, c, d)))
    return faces


def check(n, rng, drop):
    T = [random_flips(start_triangulation(n), 40 * n, rng) for _ in range(2)]
    E = [edges_of(t) for t in T]
    for e in E:
        g = nx.Graph(list(e))
        assert nx.check_planarity(g)[0] and len(e) == 3 * n - 6
    U = sorted(E[0] | E[1])
    G = [e for e in U if rng.random() > drop]
    if not G:
        return 'skip'
    enc = F.Enc(n, G)
    lexoff = bool(enc.twins)
    if lexoff:
        enc.twins = []
    base, maxvar = enc.base()
    ok_any = False
    for order in ((0, 1), (1, 0)):
        assum = []
        for i in (0, 1):
            Ei, Ti = E[order[i]], T[order[i]]
            for p in enc.pairs:
                assum.append(enc.E(i, *p) if p in Ei else -enc.E(i, *p))
            for t in enc.triples:
                assum.append(enc.F(i, *t) if frozenset(t) in Ti else -enc.F(i, *t))
        # every face of T_i must be an allowed triple
        allowed = all(tuple(sorted(f)) in enc.tidx for t in T for f in t)
        if not allowed:
            return 'FAIL: a face is not an allowed triple'
        s = Cadical153(bootstrap_with=base)
        ok = s.solve(assumptions=assum)
        s.delete()
        ok_any |= ok
    return 'ok' if ok_any else 'FAIL'


if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    res = {}
    for k in range(trials):
        n = rng.randint(7, 14)
        drop = rng.choice([0.0, 0.0, 0.02, 0.05, 0.1])
        r = check(n, rng, drop)
        res[r] = res.get(r, 0) + 1
        if r.startswith('FAIL'):
            print('FAIL at trial', k, n, drop)
    print(res)
