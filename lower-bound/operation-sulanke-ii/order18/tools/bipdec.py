#!/usr/bin/env python3
"""Exact biplanarity decision by lazy lemmas (thickness <= 2 test).

Variables x_1..x_m, one per edge of G (sorted edge order); x_i true means edge
i lies on page 1.  Every clause is implied by a valid lemma about planar
graphs, so a satisfying assignment of all lemmas is necessary for G to be
biplanar; UNSAT (re-checked by DRAT) proves that G is not biplanar.

Lemma types (each applies to both pages):
  ('sym',)            unit clause x_1 (swap the pages; sound by symmetry)
  ('kur', E)          E is a nonplanar edge set (checked independently):
                      not all of E on one page
  ('card', E, b)      E spans k vertices and b = 3k-6 (or 2k-4 when E is
                      triangle-free / bipartite): at most b edges of E on
                      each page (Euler)

A model whose two pages are both planar (checked by networkx) is a witness.

The cardinality encoding is the sequential counter of Sinz (2005) with a
fixed variable numbering, reproduced independently by check_cert.py.
"""
import ctypes
import itertools
import json
import os
import sys
import time

import networkx as nx
import numpy as np
from pysat.solvers import Cadical153

HERE = os.path.dirname(os.path.abspath(__file__))
SO = os.environ.get('EMPLANAR_SO', 'emplanar.so')  # build from tools/native/earth_moon_planar.cpp
_lib = ctypes.CDLL(SO)
_lib.planar_test.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int32)]
_lib.kuratowski_sets.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_int32), ctypes.c_int,
                                 ctypes.c_int, ctypes.c_uint32, ctypes.POINTER(ctypes.c_int32), ctypes.c_int]


def kuratowski(n, edges, tries=4, want=4, seed=1):
    m = len(edges)
    ends = (ctypes.c_int32 * (2 * m))(*[v for e in edges for v in e])
    room = 4096
    out = (ctypes.c_int32 * room)()
    cnt = _lib.kuratowski_sets(n, m, ends, tries, want, seed, out, room)
    res, p = [], 0
    for _ in range(cnt):
        L = out[p]
        res.append([out[p + 1 + j] for j in range(L)])
        p += L + 1
    return res


def seqcounter_atmost(lits, b, nextvar):
    """Sinz sequential counter: at most b of lits true.  Returns (clauses, nextvar).
    Aux s[i][j] (i=0..n-2, j=0..b-1) numbered row-major from nextvar."""
    n = len(lits)
    cls = []
    if b >= n:
        return cls, nextvar
    if b == 0:
        return [[-l] for l in lits], nextvar
    s = [[nextvar + i * b + j for j in range(b)] for i in range(n - 1)]
    nextvar += (n - 1) * b
    cls.append([-lits[0], s[0][0]])
    for j in range(1, b):
        cls.append([-s[0][j]])
    for i in range(1, n - 1):
        cls.append([-lits[i], s[i][0]])
        cls.append([-s[i - 1][0], s[i][0]])
        for j in range(1, b):
            cls.append([-lits[i], -s[i - 1][j - 1], s[i][j]])
            cls.append([-s[i - 1][j], s[i][j]])
        cls.append([-lits[i], -s[i - 1][b - 1]])
    cls.append([-lits[n - 1], -s[n - 2][b - 1]])
    return cls, nextvar


def lemma_clauses(lemma, m, nextvar):
    """Clauses of one lemma, for both pages."""
    t = lemma[0]
    if t == 'sym':
        return [[1]], nextvar
    if t == 'kur':
        E = lemma[1]
        return [[-(i + 1) for i in E], [(i + 1) for i in E]], nextvar
    if t == 'card':
        E, b = lemma[1], lemma[2]
        c1, nextvar = seqcounter_atmost([i + 1 for i in E], b, nextvar)
        c2, nextvar = seqcounter_atmost([-(i + 1) for i in E], b, nextvar)
        return c1 + c2, nextvar
    raise ValueError(t)


def build_cnf(m, lemmas):
    nextvar = m + 1
    cls = []
    for L in lemmas:
        c, nextvar = lemma_clauses(L, m, nextvar)
        cls.extend(c)
    return cls, nextvar - 1


def card_bound(edges, E):
    sub = nx.Graph([edges[i] for i in E])
    k = sub.number_of_nodes()
    if nx.is_bipartite(sub):
        return 2 * k - 4
    return 3 * k - 6


class Decider:
    def __init__(self, n, edges, seed=1):
        self.n = n
        self.edges = edges
        self.m = len(edges)
        self.idx = {e: i for i, e in enumerate(edges)}
        self.adj = [0] * n
        for u, v in edges:
            self.adj[u] |= 1 << v
            self.adj[v] |= 1 << u
        self.lemmas = []
        self.keys = set()
        self.solver = Cadical153()
        self.nextvar = self.m + 1
        self.seed = seed
        self.iters = 0

    def add(self, lemma):
        key = (lemma[0],) + tuple(tuple(x) if isinstance(x, list) else (x,) for x in lemma[1:])
        if key in self.keys:
            return False
        self.keys.add(key)
        self.lemmas.append(lemma)
        cls, self.nextvar = lemma_clauses(lemma, self.m, self.nextvar)
        for c in cls:
            self.solver.add_clause(c)
        return True

    def edges_within(self, X):
        return [i for i, (u, v) in enumerate(self.edges) if (X >> u) & 1 and (X >> v) & 1]

    def seed_lemmas(self, cliques=True, k5=True):
        self.add(('sym',))
        allE = list(range(self.m))
        self.add(('card', allE, 3 * self.n - 6))
        if cliques:
            G = nx.Graph(self.edges)
            for C in nx.find_cliques(G):
                if len(C) >= 6:
                    X = sum(1 << v for v in C)
                    self.add(('card', self.edges_within(X), 3 * len(C) - 6))
                if k5 and len(C) >= 5:
                    for Q in itertools.combinations(sorted(C), 5):
                        E = sorted(self.idx[e] for e in itertools.combinations(Q, 2))
                        self.add(('kur', E))

    def dense_subsets(self, page_edges, limit=3):
        """Vertex sets X with e_page(X) > 3|X|-6 (|X|>=3): up to `limit`, most violated first."""
        n = self.n
        adjp = [0] * n
        for u, v in page_edges:
            adjp[u] |= 1 << v
            adjp[v] |= 1 << u
        N = 1 << n
        e = np.zeros(N, dtype=np.int16)
        size = np.zeros(N, dtype=np.int16)
        idx = np.arange(N, dtype=np.int64)
        for b in range(n):
            lo, hi = 1 << b, 1 << (b + 1)
            X = idx[lo:hi]
            Y = X ^ lo
            cnt = np.zeros(hi - lo, dtype=np.int16)
            a = adjp[b]
            for w in range(b):
                if (a >> w) & 1:
                    cnt += ((Y >> w) & 1).astype(np.int16)
            e[lo:hi] = e[Y] + cnt
            size[lo:hi] = size[Y] + 1
        viol = e - (3 * size - 6)
        viol[size < 3] = -1
        best = np.argsort(-viol)[:limit]
        return [int(X) for X in best if viol[X] > 0]

    def run(self, max_iters=100000, time_limit=None, log=False):
        t0 = time.time()
        while True:
            self.iters += 1
            if time_limit and time.time() - t0 > time_limit:
                return 'TIMEOUT', None
            if not self.solver.solve():
                return 'UNSAT', None
            model = self.solver.get_model()
            val = [model[i] > 0 for i in range(self.m)]
            pages = [[e for i, e in enumerate(self.edges) if val[i]],
                     [e for i, e in enumerate(self.edges) if not val[i]]]
            added = 0
            for p in (0, 1):
                pe = pages[p]
                g = nx.Graph()
                g.add_nodes_from(range(self.n))
                g.add_edges_from(pe)
                if nx.check_planarity(g)[0]:
                    continue
                for X in self.dense_subsets(pe):
                    E = self.edges_within(X)
                    added += self.add(('card', E, card_bound(self.edges, E)))
                pidx = [i for i in range(self.m) if val[i] == (p == 0)]
                for K in kuratowski(self.n, pe, seed=self.seed + self.iters):
                    added += self.add(('kur', sorted(pidx[j] for j in K)))
            if all(nx.check_planarity(nx.Graph(pg))[0] for pg in pages):
                return 'SAT', pages
            if not added:
                raise RuntimeError('no new lemma for a nonplanar page')
            if log and self.iters % 100 == 0:
                print(f'  iter {self.iters} lemmas {len(self.lemmas)} {time.time()-t0:.1f}s', file=sys.stderr)


def complement_edges(H):
    n = H.number_of_nodes()
    return n, [(u, v) for u, v in itertools.combinations(range(n), 2) if not H.has_edge(u, v)]


if __name__ == '__main__':
    g6 = sys.argv[1]
    H = nx.from_graph6_bytes(g6.encode())
    n, edges = complement_edges(H)
    d = Decider(n, edges)
    d.seed_lemmas()
    t = time.time()
    res, pages = d.run(log=True)
    print(res, 'iters', d.iters, 'lemmas', len(d.lemmas), f'{time.time()-t:.1f}s')
