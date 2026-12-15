#!/usr/bin/env python3
"""Exact biplanarity decision: slack-restricted face encoding (facedec2) plus
(h) face counts 2n-4 per layer and (i) lex-max symmetry breaking for twin
transpositions when s = 0 (see THEOREM in ORDER18.md for soundness).

Original facedec2 description follows.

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


def seqcounter_atleast(lits, k, nextvar):
    """sum(lits) >= k.  Aux r[i][j] (i=0..n-1, j=0..k-1) means 'at least j+1 of
    lits[0..i] are true'; clauses force r true only when justified, and the
    last row's r[n-1][k-1] is asserted."""
    n = len(lits)
    if k <= 0:
        return [], nextvar
    if k > n:
        return [[]], nextvar
    r = [[nextvar + i * k + j for j in range(k)] for i in range(n)]
    nextvar += n * k
    cls = []
    for i in range(n):
        for j in range(k):
            # r[i][j] -> r[i-1][j] or (lits[i] and r[i-1][j-1])
            if i == 0:
                if j == 0:
                    cls.append([-r[0][0], lits[0]])
                else:
                    cls.append([-r[0][j]])
                continue
            if j == 0:
                cls.append([-r[i][0], r[i - 1][0], lits[i]])
            else:
                cls.append([-r[i][j], r[i - 1][j], lits[i]])
                cls.append([-r[i][j], r[i - 1][j], r[i - 1][j - 1]])
    cls.append([r[n - 1][k - 1]])
    return cls, nextvar

FACE_ATLEAST = False


DENSE_SLACK = -1
K5_CLAUSES = True
K33_CLAUSES = True
AUT_LEX = False
# (m)/(n): K9-contraction clauses (after Lemma C of S025, CLM-0091), used only
# when the slack is at least LEMMA_C_MIN_S, so the s = 0 encoding is unchanged.
LEMMA_C_MIN_S = 1
DENSE_MAX = 60


def dense_sets(n, gedges, maxslack, maxcount):
    """Vertex sets Y (6 <= |Y| < n) with 6|Y|-12 - e_G(Y) <= maxslack, smallest slack
    first (then larger |Y|); at most maxcount."""
    import numpy as np
    adj = [0] * n
    for a, b in gedges:
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    N = 1 << n
    e = np.zeros(N, dtype=np.int16)
    size = np.zeros(N, dtype=np.int16)
    idx = np.arange(N, dtype=np.int64)
    for b in range(n):
        lo, hi = 1 << b, 1 << (b + 1)
        X = idx[lo:hi]
        Y = X ^ lo
        cnt = np.zeros(hi - lo, dtype=np.int16)
        for w in range(b):
            if (adj[b] >> w) & 1:
                cnt += ((Y >> w) & 1).astype(np.int16)
        e[lo:hi] = e[Y] + cnt
        size[lo:hi] = size[Y] + 1
    slack = 6 * size - 12 - e
    ok = (size >= 6) & (size < n) & (slack <= maxslack)
    cand = np.nonzero(ok)[0]
    order = np.lexsort((-size[cand], slack[cand]))
    out = []
    for c in cand[order][:maxcount]:
        out.append([v for v in range(n) if (int(c) >> v) & 1])
    return out


class Enc:
    def __init__(self, n, gedges, allow_extra=True):
        self.n = n
        self.allow_extra = allow_extra
        self.gset = set(tuple(sorted(e)) for e in gedges)
        self.gedges = sorted(self.gset)
        self.s = 2 * (3 * n - 6) - len(self.gedges)
        assert self.s >= 0, 'more than 6n-12 edges'
        allp = list(itertools.combinations(range(n), 2))
        self.pairs = [p for p in allp if p in self.gset or (self.s >= 1 and allow_extra)]
        self.pidx = {p: k for k, p in enumerate(self.pairs)}
        self.triples = []
        for t in itertools.combinations(range(n), 3):
            ps = list(itertools.combinations(t, 2))
            if all(p in self.pidx for p in ps) and sum(p not in self.gset for p in ps) <= self.s:
                self.triples.append(t)
        self.tidx = {t: k for k, t in enumerate(self.triples)}
        self.NP, self.NT = len(self.pairs), len(self.triples)
        self.dense_sets = dense_sets(n, self.gedges, DENSE_SLACK, DENSE_MAX)
        self.autgens = []
        if AUT_LEX:
            import pynauty
            gadj = {v: [] for v in range(n)}
            for (a, b) in self.gedges:
                gadj[a].append(b)
                gadj[b].append(a)
            gens = pynauty.autgrp(pynauty.Graph(n, adjacency_dict=gadj))[0]
            self.autgens = [list(g) for g in gens]
        self.k33s = []
        if K33_CLAUSES:
            gG = nx.Graph(self.gedges)
            seen33 = set()
            groups33 = {}
            for v in range(n):
                groups33.setdefault(frozenset(gG[v]) | {v}, []).append(v)
            for grp in groups33.values():
                if len(grp) < 3:
                    continue
                common = sorted(set(gG[grp[0]]) - set(grp))
                for A3 in itertools.combinations(sorted(grp), 3):
                    for B3 in itertools.combinations(common, 3):
                        key = (A3, B3) if A3 < B3 else (B3, A3)
                        if key not in seen33:
                            seen33.add(key)
                            self.k33s.append(key)
        self.k5s = []
        if K5_CLAUSES:
            gG = nx.Graph(self.gedges)
            seen5 = set()
            for C in nx.find_cliques(gG):
                if len(C) >= 5:
                    for Q5 in itertools.combinations(sorted(C), 5):
                        if Q5 not in seen5:
                            seen5.add(Q5)
                            self.k5s.append(Q5)
        self.lc2, self.lb2 = [], []
        if self.s >= LEMMA_C_MIN_S:
            gG = nx.Graph(self.gedges)
            gG.add_nodes_from(range(n))
            k8s = set()
            for C in nx.find_cliques(gG):
                if len(C) >= 8:
                    for Q in itertools.combinations(sorted(C), 8):
                        k8s.add(Q)
            lb = set()
            for Q in sorted(k8s):
                Qs = set(Q)
                out = [v for v in range(n) if v not in Qs]
                for r in out:
                    M = sorted(Qs - set(gG[r]))
                    for r2 in out:
                        if r2 == r or tuple(sorted((r, r2))) not in self.pidx:
                            continue
                        if all(tuple(sorted((r2, q))) in self.pidx for q in M) and \
                                sum(not gG.has_edge(r2, q) for q in M) + (not gG.has_edge(r, r2)) <= 1:
                            self.lc2.append((Q, r, r2, M))
                        if r < r2 and all(gG.has_edge(r2, q) for q in M):
                            lb.add((r, r2))
            self.lb2 = sorted(lb)
        # closed twins of G: equal closed neighbourhoods; consecutive transpositions
        nbr = {v: {v} for v in range(n)}
        for (a, b) in self.gedges:
            nbr[a].add(b)
            nbr[b].add(a)
        groups = {}
        for v in range(n):
            groups.setdefault(frozenset(nbr[v]), []).append(v)
        self.twins = []
        for grp in groups.values():
            grp = sorted(grp)
            for a, b in zip(grp, grp[1:]):
                self.twins.append((a, b))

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
        if self.s == 0:
            cls.append([self.E(0, *self.gedges[0])])
        else:
            # lex-max over S = [E(0,g1), E(1,g1), E(0,g2), E(1,g2), ...] (edges of G
            # in sorted order) for the layer swap and for twin transpositions
            S = []
            for g in self.gedges:
                S += [self.E(0, *g), self.E(1, *g)]
            gpos = {g: k for k, g in enumerate(self.gedges)}
            perms = []
            swap = []
            for k in range(len(self.gedges)):
                swap += [2 * k + 1, 2 * k]
            perms.append(swap)
            for (u, u2) in self.twins:
                def tau(x, u=u, u2=u2):
                    return u2 if x == u else (u if x == u2 else x)
                pm = []
                for k, g in enumerate(self.gedges):
                    q = tuple(sorted((tau(g[0]), tau(g[1]))))
                    kq = gpos[q]
                    pm += [2 * kq, 2 * kq + 1]
                perms.append(pm)
            for g in self.autgens:
                ginv = [0] * n
                for a, b in enumerate(g):
                    ginv[b] = a
                prev = None
                for k, p in enumerate(self.gedges):
                    q = tuple(sorted((ginv[p[0]], ginv[p[1]])))
                    if q == p:
                        continue
                    kq = gpos[q]
                    for j in (0, 1):
                        a, b = S[2 * k + j], S[2 * kq + j]
                        cls.append(([-prev] if prev else []) + [a, -b])
                        e = nv
                        nv += 1
                        cls.append(([-prev] if prev else []) + [-a, -b, e])
                        cls.append(([-prev] if prev else []) + [a, b, e])
                        prev = e
            for pm in perms:
                prev = None
                for k in range(len(S)):
                    if pm[k] <= k:
                        continue
                    a, b = S[k], S[pm[k]]
                    cls.append(([-prev] if prev else []) + [a, -b])
                    e = nv
                    nv += 1
                    cls.append(([-prev] if prev else []) + [-a, -b, e])
                    cls.append(([-prev] if prev else []) + [a, b, e])
                    prev = e

        # (j) Euler on dense vertex sets: for each listed Y, each layer has at most
        #     3|Y|-6 allowed pairs inside Y (planar triangulation restricted to Y)
        for Y in self.dense_sets:
            Ys = set(Y)
            for i in (0, 1):
                lits = [self.E(i, *p) for p in self.pairs if p[0] in Ys and p[1] in Ys]
                c, nv = seqcounter_atmost(lits, 3 * len(Y) - 6, nv)
                cls.extend(c)
        # (k) Kuratowski: no layer contains a K5 of G (each listed 5-clique)
        for Q5 in self.k5s:
            for i in (0, 1):
                cls.append([-self.E(i, *p) for p in itertools.combinations(Q5, 2)])
        # (l) Kuratowski: no layer contains a listed K3,3 of G
        for (A3, B3) in self.k33s:
            for i in (0, 1):
                cls.append([-self.E(i, a, b) for a in A3 for b in B3])
        # (m) K9 contraction in one layer.  Q a K8 of G, r, r' outside Q, M = Q - N(r).
        # If rr' and every r'q (q in M) lie in layer i, contracting rr' in layer i and
        # deleting r' from the other layer leaves two planar graphs on Q + r whose
        # union contains K9: impossible.  (n) If {r, r'} dominates Q (Q in N(r) u N(r'))
        # and rr' lies in both layers, contracting it in both gives the same K9.
        if self.s >= LEMMA_C_MIN_S:
            for (Q, r, r2, M) in self.lc2:
                for i in (0, 1):
                    cls.append([-self.E(i, r, r2)] + [-self.E(i, r2, q) for q in M])
            for (r, r2) in self.lb2:
                cls.append([-self.E(0, r, r2), -self.E(1, r, r2)])
        # (h) face count: each layer has exactly 2n-4 faces (Euler; valid for sphere triangulations)
        for i in (0, 1):
            fls = [self.F(i, *t) for t in self.triples]
            c, nv = seqcounter_atmost(fls, 2 * n - 4, nv)
            cls.extend(c)
            if FACE_ATLEAST:
                c, nv = seqcounter_atleast(fls, 2 * n - 4, nv)
                cls.extend(c)
        # (i) lex-leader (lex-max) for twin transpositions, only when s == 0:
        # z_p = E(0,p) over the edges of G in sorted order; the layer swap maps
        # z to its complement, whose lex-max condition is (g); a transposition
        # of closed twins u, u' of G is an automorphism of G.
        if self.s == 0 and self.autgens:
            zpos = {p: k for k, p in enumerate(self.gedges)}
            for g in self.autgens:
                # (g.z)_q = z_{g^-1(q)}; chain over moved positions q in order
                ginv = [0] * n
                for a, b in enumerate(g):
                    ginv[b] = a
                prev = None
                for k, p in enumerate(self.gedges):
                    q = tuple(sorted((ginv[p[0]], ginv[p[1]])))
                    if q == p:
                        continue
                    a, b = self.E(0, *p), self.E(0, *q)
                    cls.append(([-prev] if prev else []) + [a, -b])
                    e = nv
                    nv += 1
                    cls.append(([-prev] if prev else []) + [-a, -b, e])
                    cls.append(([-prev] if prev else []) + [a, b, e])
                    prev = e
        if self.s == 0 and self.twins:
            zpos = {p: k for k, p in enumerate(self.gedges)}
            for (u, u2) in self.twins:
                def tau(x):
                    return u2 if x == u else (u if x == u2 else x)
                moved = []
                for k, p in enumerate(self.gedges):
                    q = tuple(sorted((tau(p[0]), tau(p[1]))))
                    if q != p and zpos[q] > k:
                        moved.append((p, q))
                prev = None
                for (p, q) in moved:
                    a, b = self.E(0, *p), self.E(0, *q)
                    if prev is None:
                        cls.append([a, -b])
                    else:
                        cls.append([-prev, a, -b])
                    e = nv
                    nv += 1
                    if prev is None:
                        cls.append([-a, -b, e])
                        cls.append([a, b, e])
                    else:
                        cls.append([-prev, -a, -b, e])
                        cls.append([-prev, a, b, e])
                    prev = e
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


def decide(n, gedges, time_limit=None, log=False, allow_extra=True):
    enc = Enc(n, gedges, allow_extra=allow_extra)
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
