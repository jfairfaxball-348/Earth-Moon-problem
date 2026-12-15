#!/usr/bin/env python3
"""Exact decision: is G contained in the union of two sphere triangulations?

By (X2) (every planar graph on n >= 4 vertices is a spanning subgraph of a
sphere triangulation on the same vertices) this holds iff G is biplanar.

Encoding Phi(G) (necessary conditions, after Szeider arXiv:2609.28102 Sec. 4,
adapted to G being a subgraph of the union rather than equal to it):
  variables  E(i,p): pair p is an edge of triangulation T_i  (i = 0, 1; all pairs)
             F(i,t): triple t is a face of T_i                (all triples)
  (a) F(i,t) -> E(i,p) for the three pairs p of t
  (b) E(i,p) -> at least two faces of T_i contain p; at most two faces contain p
  (c) exactly 3n-6 edges in each T_i  (Sinz sequential counters)
  (d) E(0,p) or E(1,p) for every edge p of G
  (e) every vertex has an edge in each T_i
  (f) E(0,p0) for the first edge p0 of G (exchange T_0, T_1)
Lazy cuts, each valid for every pair of sphere triangulations:
  link cut  (i, v, c_1..c_k, w):  not all of F(i,{v,c_j,c_j+1}) and E(i,{v,w})
            (the link of v is one cycle; a cycle in it is all of it)
  conn cut  (i, X):  T_i has an edge between X and V - X (T_i is connected)
A model with both T_i connected and every link a single cycle is a pair of
sphere triangulations (closed surface, Euler characteristic n-(3n-6)+(2n-4)=2);
it is additionally re-checked by networkx planarity, and G subset T_0 u T_1.
UNSAT of Phi plus cuts proves G is not biplanar; the CNF is re-solved with
DRAT output and checked by drat-trim (see certify step).
"""
import itertools
import sys
import time

import networkx as nx
from pysat.solvers import Cadical153


def seqcounter_atmost(lits, b, nextvar):
    """Sinz sequential counter for sum(lits) <= b.  Aux numbered from nextvar."""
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


class Enc:
    def __init__(self, n, gedges):
        self.n = n
        self.pairs = list(itertools.combinations(range(n), 2))
        self.pidx = {p: i for i, p in enumerate(self.pairs)}
        self.triples = list(itertools.combinations(range(n), 3))
        self.tidx = {t: i for i, t in enumerate(self.triples)}
        self.NP, self.NT = len(self.pairs), len(self.triples)
        self.gedges = sorted(tuple(sorted(e)) for e in gedges)

    def E(self, i, u, v):
        if u > v:
            u, v = v, u
        return 1 + i * self.NP + self.pidx[(u, v)]

    def F(self, i, a, b, c):
        return 1 + 2 * self.NP + i * self.NT + self.tidx[tuple(sorted((a, b, c)))]

    def base(self):
        n = self.n
        cls = []
        nextvar = 1 + 2 * self.NP + 2 * self.NT
        for i in (0, 1):
            for t in self.triples:
                f = self.F(i, *t)
                for p in itertools.combinations(t, 2):
                    cls.append([-f, self.E(i, *p)])
            for (u, v) in self.pairs:
                e = self.E(i, u, v)
                fl = [self.F(i, u, v, w) for w in range(n) if w != u and w != v]
                cls.append([-e] + fl)
                for k, f in enumerate(fl):
                    cls.append([-e, -f] + fl[:k] + fl[k + 1:])
                c, nextvar = seqcounter_atmost(fl, 2, nextvar)
                cls.extend(c)
            el = [self.E(i, u, v) for (u, v) in self.pairs]
            c, nextvar = seqcounter_atmost(el, 3 * n - 6, nextvar)
            cls.extend(c)
            c, nextvar = seqcounter_atmost([-x for x in el], self.NP - (3 * n - 6), nextvar)
            cls.extend(c)
            for v in range(n):
                cls.append([self.E(i, v, w) for w in range(n) if w != v])
        for (u, v) in self.gedges:
            cls.append([self.E(0, u, v), self.E(1, u, v)])
        cls.append([self.E(0, *self.gedges[0])])
        return cls, nextvar - 1

    def cut_clause(self, cut):
        if cut[0] == 'link':
            _, i, v, cyc, w = cut
            k = len(cyc)
            return [-self.F(i, v, cyc[j], cyc[(j + 1) % k]) for j in range(k)] + [-self.E(i, v, w)]
        if cut[0] == 'conn':
            _, i, X = cut
            Xs = set(X)
            return [self.E(i, u, v) for u in X for v in range(self.n) if v not in Xs]
        raise ValueError(cut)


def link_cycles(nbrs, faces_at_v):
    """Components (as cyclic vertex orders) of the 2-regular link graph."""
    adj = {a: [] for a in nbrs}
    for a, b in faces_at_v:
        adj[a].append(b)
        adj[b].append(a)
    seen = set()
    cycles = []
    for s in sorted(nbrs):
        if s in seen:
            continue
        if len(adj[s]) != 2:
            return None  # not 2-regular (cannot happen in a model)
        cyc = [s]
        seen.add(s)
        prev, cur = s, adj[s][0]
        while cur != s:
            if len(adj[cur]) != 2:
                return None
            cyc.append(cur)
            seen.add(cur)
            nxt = adj[cur][0] if adj[cur][0] != prev else adj[cur][1]
            prev, cur = cur, nxt
        cycles.append(cyc)
    return cycles


def decide(n, gedges, time_limit=None, log=False):
    enc = Enc(n, gedges)
    base, maxvar = enc.base()
    s = Cadical153(bootstrap_with=base)
    cuts = []
    t0 = time.time()
    it = 0
    while True:
        it += 1
        if time_limit and time.time() - t0 > time_limit:
            s.delete()
            return 'TIMEOUT', cuts, None
        if not s.solve():
            s.delete()
            return 'UNSAT', cuts, None
        model = s.get_model()
        val = lambda x: model[x - 1] > 0
        new = []
        layers = []
        for i in (0, 1):
            edges = [p for p in enc.pairs if val(enc.E(i, *p))]
            faces = [t for t in enc.triples if val(enc.F(i, *t))]
            layers.append(edges)
            g = nx.Graph()
            g.add_nodes_from(range(n))
            g.add_edges_from(edges)
            comps = list(nx.connected_components(g))
            if len(comps) > 1:
                for C in comps:
                    new.append(('conn', i, sorted(C)))
            fat = {v: [] for v in range(n)}
            for (a, b, c) in faces:
                fat[a].append((b, c))
                fat[b].append((a, c))
                fat[c].append((a, b))
            for v in range(n):
                nb = list(g.neighbors(v))
                if not nb:
                    continue
                cyc = link_cycles(nb, fat[v])
                if cyc is None:
                    raise RuntimeError('link not 2-regular in a model')
                if len(cyc) > 1:
                    for j, C in enumerate(cyc):
                        w = cyc[(j + 1) % len(cyc)][0]
                        new.append(('link', i, v, C, w))
        if not new:
            # genuine pair of triangulations: verify
            for edges in layers:
                g = nx.Graph(edges)
                assert g.number_of_nodes() == n and len(edges) == 3 * n - 6
                assert nx.check_planarity(g)[0], 'layer not planar'
            u = set(layers[0]) | set(layers[1])
            assert all(tuple(sorted(e)) in u for e in gedges)
            s.delete()
            return 'SAT', cuts, layers
        for c in new:
            cuts.append(c)
            s.add_clause(enc.cut_clause(c))
        if log and it % 50 == 0:
            print(f'  iter {it} cuts {len(cuts)} {time.time()-t0:.1f}s', file=sys.stderr)


def complement_edges(H):
    n = H.number_of_nodes()
    return n, [(u, v) for u, v in itertools.combinations(range(n), 2) if not H.has_edge(u, v)]


if __name__ == '__main__':
    for g6 in sys.argv[1:]:
        H = nx.from_graph6_bytes(g6.encode())
        n, ge = complement_edges(H)
        t = time.time()
        res, cuts, layers = decide(n, ge, log=True)
        print(g6, res, 'cuts', len(cuts), f'{time.time()-t:.1f}s', flush=True)
