#!/usr/bin/env python3
"""Exact biplanarity decision with the slack-restricted face encoding.

Question: is G (n >= 4 vertices, e(G) <= 6n-12) contained in T_0 u T_1 for two
sphere triangulations T_0, T_1 on V(G)?  By (X2) this holds iff G is biplanar.

Slack identity (proved): |T_0| + |T_1| = 2(3n-6) = |T_0 u T_1| + |T_0 n T_1|, and
T_0 u T_1 = E(G) + X with X the non-edges of G used by some T_i.  Hence
      |X| + |T_0 n T_1| = s := 2(3n-6) - e(G).
So at most s non-edges of G are used, and a triple can be a face only if at
most s of its pairs are non-edges of G.

Encoding (all clauses are satisfied by the indicator assignment of any pair of
sphere triangulations covering G; listed in this order with fixed numbering):
  variables  E(i,p) for i in {0,1} and every allowed pair p (edges of G; and
             non-edges of G only when s >= 1), F(i,t) for every allowed triple
             t (all three pairs allowed, at most s non-edges of G among them)
  (a) F(i,t) -> E(i,p) for the three pairs p of t
  (b) E(i,p) -> at least two allowed faces of layer i contain p; at most two do
  (c) sum_p E(i,p) = 3n-6 for each layer (sequential counters)
  (d) E(0,p) or E(1,p) for every edge p of G
  (e) every vertex has an edge in each layer
  (f) slack: D(p) <-> E(0,p) & E(1,p) for edges of G, Z(p) <-> E(0,p) v E(1,p)
      for allowed non-edges; at most s of the D's and Z's are true
  (g) E(0,p0) for the first edge p0 of G (exchange the layers)
Lazy cuts (valid for every sphere triangulation):
  ('link', i, v, [c_1..c_k], w): the faces v c_j c_{j+1} (cyclically) and the
        edge vw are not all in layer i  (the link of v is a single cycle)
  ('conn', i, X): layer i has an allowed pair between X and V - X (connected)
A model satisfying all cuts is checked to be two planar triangulations
covering G (networkx), so SAT answers are verified witnesses.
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
        self.gset = set(tuple(sorted(e)) for e in gedges)
        self.gedges = sorted(self.gset)
        self.s = 2 * (3 * n - 6) - len(self.gedges)
        assert self.s >= 0, 'more than 6n-12 edges'
        allp = list(itertools.combinations(range(n), 2))
        self.pairs = [p for p in allp if p in self.gset or self.s >= 1]
        self.pidx = {p: k for k, p in enumerate(self.pairs)}
        self.triples = []
        for t in itertools.combinations(range(n), 3):
            ps = list(itertools.combinations(t, 2))
            if all(p in self.pidx for p in ps) and sum(p not in self.gset for p in ps) <= self.s:
                self.triples.append(t)
        self.tidx = {t: k for k, t in enumerate(self.triples)}
        self.NP, self.NT = len(self.pairs), len(self.triples)

    def E(self, i, u, v):
        if u > v:
            u, v = v, u
        return 1 + i * self.NP + self.pidx[(u, v)]

    def F(self, i, a, b, c):
        return 1 + 2 * self.NP + i * self.NT + self.tidx[tuple(sorted((a, b, c)))]

    def base(self):
        n = self.n
        cls = []
        nv = 1 + 2 * self.NP + 2 * self.NT
        faces_of = {p: [] for p in self.pairs}
        for t in self.triples:
            for p in itertools.combinations(t, 2):
                faces_of[p].append(t)
        for i in (0, 1):
            for t in self.triples:
                f = self.F(i, *t)
                for p in itertools.combinations(t, 2):
                    cls.append([-f, self.E(i, *p)])
            for p in self.pairs:
                e = self.E(i, *p)
                fl = [self.F(i, *t) for t in faces_of[p]]
                cls.append([-e] + fl)
                for k, f in enumerate(fl):
                    cls.append([-e, -f] + fl[:k] + fl[k + 1:])
                c, nv = seqcounter_atmost(fl, 2, nv)
                cls.extend(c)
            el = [self.E(i, *p) for p in self.pairs]
            c, nv = seqcounter_atmost(el, 3 * n - 6, nv)
            cls.extend(c)
            c, nv = seqcounter_atmost([-x for x in el], self.NP - (3 * n - 6), nv)
            cls.extend(c)
            for v in range(n):
                cls.append([self.E(i, *p) for p in self.pairs if v in p])
        for p in self.gedges:
            cls.append([self.E(0, *p), self.E(1, *p)])
        slack_lits = []
        for p in self.pairs:
            a, b = self.E(0, *p), self.E(1, *p)
            x = nv
            nv += 1
            if p in self.gset:   # x <-> a & b
                cls += [[-x, a], [-x, b], [x, -a, -b]]
            else:                # x <-> a | b
                cls += [[x, -a], [x, -b], [-x, a, b]]
            slack_lits.append(x)
        c, nv = seqcounter_atmost(slack_lits, self.s, nv)
        cls.extend(c)
        cls.append([self.E(0, *self.gedges[0])])
        return cls, nv - 1

    def cut_clause(self, cut):
        if cut[0] == 'link':
            _, i, v, cyc, w = cut
            k = len(cyc)
            out = []
            for j in range(k):
                t = tuple(sorted((v, cyc[j], cyc[(j + 1) % k])))
                if t not in self.tidx:
                    return None  # face impossible: clause trivially satisfied
                out.append(-self.F(i, *t))
            if tuple(sorted((v, w))) not in self.pidx:
                return None
            return out + [-self.E(i, v, w)]
        if cut[0] == 'conn':
            _, i, X = cut
            Xs = set(X)
            return [self.E(i, *p) for p in self.pairs if (p[0] in Xs) != (p[1] in Xs)]
        raise ValueError(cut)


def link_cycles(nbrs, faces_at_v):
    adj = {a: [] for a in nbrs}
    for a, b in faces_at_v:
        adj[a].append(b)
        adj[b].append(a)
    seen, cycles = set(), []
    for s0 in sorted(nbrs):
        if s0 in seen:
            continue
        if len(adj[s0]) != 2:
            return None
        cyc = [s0]
        seen.add(s0)
        prev, cur = s0, adj[s0][0]
        while cur != s0:
            if len(adj[cur]) != 2:
                return None
            cyc.append(cur)
            seen.add(cur)
            nxt = adj[cur][0] if adj[cur][0] != prev else adj[cur][1]
            prev, cur = cur, nxt
        cycles.append(cyc)
    return cycles


def model_cuts(enc, val):
    n = enc.n
    new, layers = [], []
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
                    new.append(('link', i, v, C, cyc[(j + 1) % len(cyc)][0]))
    return new, layers


def decide(n, gedges, time_limit=None, log=False):
    enc = Enc(n, gedges)
    base, maxvar = enc.base()
    s = Cadical153(bootstrap_with=base)
    cuts = []
    t0 = time.time()
    it = 0
    try:
        while True:
            it += 1
            if time_limit and time.time() - t0 > time_limit:
                return 'TIMEOUT', cuts, None
            if not s.solve():
                return 'UNSAT', cuts, None
            model = s.get_model()
            mset = set(l for l in model if l > 0)
            new, layers = model_cuts(enc, lambda x: x in mset)
            if not new:
                for edges in layers:
                    g = nx.Graph(edges)
                    assert g.number_of_nodes() == n and len(edges) == 3 * n - 6
                    assert nx.check_planarity(g)[0], 'layer not planar'
                u = set(layers[0]) | set(layers[1])
                assert all(p in u for p in enc.gedges)
                return 'SAT', cuts, layers
            added = 0
            for c in new:
                cl = enc.cut_clause(c)
                if cl is None:
                    continue
                cuts.append(c)
                s.add_clause(cl)
                added += 1
            if not added:
                raise RuntimeError('no effective cut')
            if log and it % 50 == 0:
                print(f'  iter {it} cuts {len(cuts)} {time.time()-t0:.1f}s', file=sys.stderr)
    finally:
        s.delete()


def complement_edges(H):
    n = H.number_of_nodes()
    return n, [(u, v) for u, v in itertools.combinations(range(n), 2) if not H.has_edge(u, v)]


if __name__ == '__main__':
    for g6 in sys.argv[1:]:
        H = nx.from_graph6_bytes(g6.encode())
        n, ge = complement_edges(H)
        t = time.time()
        res, cuts, layers = decide(n, ge, log=True)
        print(g6, H.number_of_edges(), res, 'cuts', len(cuts), f'{time.time()-t:.1f}s', flush=True)
