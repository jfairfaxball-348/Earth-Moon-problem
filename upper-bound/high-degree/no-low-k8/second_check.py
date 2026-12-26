"""A second check of reductions found by search_k8.cpp, written from README.md and sharing no code with check_k8.cpp.

    python3 second_check.py FOLDER 20                   20 random drawings among those done by "run_k8.py all FOLDER --keep"
    python3 second_check.py drawings.txt < records      all drawings in an output of search_k8
    python3 second_check.py -t placements.txt.gz        the facts must accept true placements from real graphs

It is slow (about a minute for each drawing) and meant for samples.  Differences from check_k8.cpp:
  - what the premises of a reduction imply (two vertices are different, a vertex is not joined to another, no neighbour is
    counted at a corner, a vertex cannot lie in a region) is decided by a SAT solver from the facts F1 to F16, not by
    looking for certain premises;
  - all possible regions of a vertex without a place are tried one by one;
  - planarity is tested by networkx, and another SAT solver refutes the clauses (without a proof).
Needs networkx and python-sat.  The format of the drawings and records is explained in check_k8.cpp.
"""
import glob
import gzip
import itertools
import multiprocessing
import os
import random
import sys
import time

import networkx as nx
from pysat.solvers import Solver


class Drawing:
    def __init__(self, line):
        t = iter(map(int, line.split()))
        self.at, self.region, self.next, self.prev, self.layer, self.walks = [], [], [], [], [], []
        for f in range(next(t)):
            self.layer.append(next(t))
            self.walks.append([])
            for _ in range(next(t)):
                m, base = next(t), len(self.at)
                self.at += [next(t) for _ in range(m)]
                self.region += [f] * m
                self.next += [base + (i + 1) % m for i in range(m)]
                self.prev += [base + (i - 1) % m for i in range(m)]
                self.walks[f].append(list(range(base, base + m)))
        self.corners = range(len(self.at))
        self.sides = [c for c in self.corners if self.next[c] != c]      # the side c runs from the corner c to next[c]
        self.edge = {}
        for c in self.sides:
            self.edge.setdefault(frozenset((self.at[c], self.at[self.next[c]])), []).append(c)
        assert len(self.edge) == 28 and all(len(v) == 2 and len({self.lay(c) for c in v}) == 1 for v in self.edge.values())

    def lay(self, c):
        return self.layer[self.region[c]]

    def of(self, f):
        return [c for w in self.walks[f] for c in w]

    def sides_of(self, f):
        return [c for w in self.walks[f] if len(w) > 1 for c in w]

    def joined(self, x, y, l):
        return self.lay(self.edge[frozenset((x, y))][0]) == l

    def isolated(self, q, l):
        return not any(self.at[c] == q and self.lay(c) == l for c in self.sides)


class Facts:
    """F1 to F16 as clauses.  Unknowns have names such as ('E', o, p).  real: without F14 and F16, which use that G is a counterexample."""

    def __init__(self, D, further, real=False):
        self.D, self.clauses, self.names, self.count, self.real = D, [], {}, 0, real
        self.half = {}
        for f in range(len(D.layer)):
            self.region_facts(f)
        for l in (0, 1):                                                                # F1
            self.clauses.append([self.v('U', f) for f in range(len(D.layer)) if D.layer[f] == l])
        for o in D.sides:
            self.apex_facts(o)
        for f in range(len(D.layer)):
            self.equal_facts(f)
            self.cut_facts(f)
            self.single_facts(f)
        for c in D.corners:
            if self.v('V', c):
                self.virtual_facts(c)
        for c in D.corners:
            self.number_facts(c)
        if further:
            for f in range(len(D.layer)):
                for c, d in itertools.permutations(D.of(f), 2):
                    if D.at[c] != D.at[d]:
                        self.common_facts(c, d)
        for q in range(8):
            self.degree_facts(q)

    def new(self):
        self.count += 1
        return self.count

    def add(self, *c):
        """A clause.  None stands for a statement that is false."""
        self.clauses.append([x for x in c if x is not None])

    def v(self, kind, a, b=None):
        """The variable of a statement, or None if the statement is false for trivial reasons."""
        D = self.D
        if kind == 'E' and a > b or kind == 'X' and D.lay(a) == 1 or kind == 'C' and a > b:
            a, b = b, a
        if kind == 'E':
            assert D.region[a] == D.region[b]
        if kind == 'X':
            assert D.lay(a) == 0 and D.lay(b) == 1
        if kind in 'JS':
            assert D.region[a] == D.region[b]
        if kind == 'R':
            assert D.lay(a) != D.layer[b]
        if kind == 'V' and not self.possible_virtual(a):
            return None
        if (kind, a, b) not in self.names:
            self.names[kind, a, b] = self.new()
        return self.names[kind, a, b]

    def either(self, xs):
        """A new variable for: one of xs holds."""
        xs = [x for x in xs if x is not None]
        y = self.new()
        self.add(-y, *xs)
        for x in xs:
            self.add(y, -x)
        return y

    def both(self, a, b):
        return -self.either([-a, -b])

    def loose(self, l):
        x = self.v('L', 0)
        return x if l == 0 else -x

    def bends(self, c):
        """The two neighbours of the corner c on its walk, if they are different and not joined in this layer."""
        D = self.D
        x, y = D.at[D.prev[c]], D.at[D.next[c]]
        return (x, y) if D.next[c] != c and x != y and not D.joined(x, y, D.lay(c)) else None

    def earlier(self, c):
        D = self.D
        return [e for e in D.of(D.region[c]) if e < c and D.at[e] == D.at[c] and self.bends(e)]

    def possible_virtual(self, c):
        return bool(self.bends(c) and self.earlier(c))

    def angle(self, y, z):
        """F13: a variable that implies <yz>."""
        D, key = self.D, frozenset((y, z))
        if key not in self.half:
            t = self.half[key] = self.new()
            ways = []
            for o, p in itertools.permutations(D.edge[key]):
                f, g = D.region[o], D.region[p]
                if len(D.walks[f]) == 1 and len(D.walks[f][0]) == 3:
                    a, w = ({D.at[c] for c in D.of(f)} - key).pop(), self.new()
                    self.add(-w, -self.v('U', f))
                    self.add(-w, -self.v('U', g), *(self.both(self.v('E', p, c), self.v('E', p, D.prev[c])) for c in D.sides_of(g) if D.at[c] == a))
                    ways.append(w)
            self.add(-t, *ways)
        return self.half[key]

    def region_facts(self, f):                                                          # F1
        D, u, l = self.D, self.v('U', f), self.D.layer[f]
        if len(D.walks[f]) > 1:
            return self.add(u)
        poly = [D.at[c] for c in D.walks[f][0]]
        if len(poly) == 3:
            return

        def cut(i, j):                       # can the part of the polygon from i to j be cut into triangles?
            return j == i + 1 or any(good(i, k) and good(k, j) for k in range(i + 1, j))

        def good(i, j):
            if (i, j) not in memo:
                memo[i, j] = (j == i + 1 or poly[i] != poly[j] and not D.joined(poly[i], poly[j], l)) and cut(i, j)
            return memo[i, j]
        memo = {}
        if not cut(0, len(poly) - 1):
            return self.add(u)
        self.add(u, self.loose(l))
        for x, y in itertools.combinations(sorted(set(poly)), 2):
            if not D.joined(x, y, l):
                self.add(u, self.angle(x, y))

    def apex_facts(self, o):
        D, f = self.D, self.D.region[o]
        u = self.v('U', f)
        for c in (o, D.next[o]):                                                        # F2
            self.add(-u, self.v('J', o, c))
        others = [g for g in range(len(D.layer)) if D.layer[g] != D.layer[f]]           # F3
        self.add(-u, *(self.v('R', o, g) for g in others))
        for g in others:
            self.add(-self.v('R', o, g), self.v('U', g))
            self.add(-self.v('R', o, g), u)
        for g, h in itertools.combinations(others, 2):
            self.add(-self.v('R', o, g), -self.v('R', o, h))
        at = [[c for c in D.of(f) if D.at[c] == q] for q in range(8)]
        for q in range(8):
            n = self.names['N', o, q] = self.either([self.v('J', o, c) for c in at[q]])
            for c, d in itertools.combinations(at[q], 2):                               # F5
                self.add(-self.v('J', o, c), -self.v('J', o, d), self.v('V', c), self.v('V', d))
        self.add(*(-self.names['N', o, q] for q in range(8)))                           # F4
        for c in D.of(f):
            self.add(-self.v('J', o, c), u)

    def equal_facts(self, f):                                                           # F6
        D, S = self.D, self.D.sides_of(f)
        other = [x for x in D.sides if D.lay(x) != D.layer[f]]
        for o in S:
            self.add(-self.v('U', f), self.v('E', o, o))
            for x in other:
                self.add(-self.v('X', o, x), self.v('R', o, D.region[x]))
        for o, p in itertools.product(S, S):
            e = self.v('E', o, p)
            self.add(-e, self.v('U', f))
            if o == p:
                continue
            for r in S:
                self.add(-e, -self.v('E', p, r), self.v('E', o, r))
            for c in D.of(f):
                self.add(-e, -self.v('J', o, c), self.v('J', p, c))
            for g in range(len(D.layer)):
                if D.layer[g] != D.layer[f]:
                    self.add(-e, -self.v('R', o, g), self.v('R', p, g))
            for x in other:
                self.add(-e, -self.v('X', o, x), self.v('X', p, x))
                self.add(e, -self.v('X', o, x), -self.v('X', p, x))

    def cut_facts(self, f):                                                             # F7
        D = self.D
        for c in D.sides_of(f):
            for o in D.sides_of(f):
                self.add(-self.v('E', D.prev[c], c), -self.v('J', o, c), self.v('E', o, c))
        for w in D.walks[f]:
            m = len(w)
            for i, j in itertools.permutations(range(m), 2):                            # the side w[i], the corner w[j]
                for start, k in ((i + 1, (j - i) % m - 1), (j, (i - j) % m)):           # from next[i] to j and from j to i: k sides
                    part = [w[(start + r) % m] for r in range(k + 1)]                   # the corners on this part; the sides are part[:k]
                    for p in part[:k]:
                        for c in w:
                            if c not in part:
                                self.add(-self.v('J', w[i], w[j]), -self.v('J', p, c), self.v('E', w[i], p))

    def single_facts(self, f):                                                          # F8 and F9. ('A', f): only one outside vertex
        D, a, u = self.D, self.v('A', f), self.v('U', f)
        S = D.sides_of(f)
        self.add(-a, u)
        for o, p in itertools.combinations(S, 2):
            self.add(-a, self.v('E', o, p))
        if len(D.walks[f]) > 1:
            self.add(-a, self.loose(D.layer[f]))
            for o in S:
                for c in D.of(f):
                    self.add(-a, self.v('J', o, c))
        for w in D.walks[f]:
            if len(w) > 1:
                self.add(a, -u, *(-self.v('E', w[0], p) for p in w[1:]))
        for x in D.sides:
            if D.lay(x) != D.layer[f]:
                self.add(-a, -self.v('R', x, f), self.v('X', x, S[0]))
                for y in D.sides_of(D.region[x]):
                    self.add(-a, -self.v('R', x, f), -self.v('R', y, f), self.v('E', x, y))

    def virtual_facts(self, c):                                                         # F12
        D, v = self.D, self.v('V', c)
        self.add(-v, self.v('U', D.region[c]))
        self.add(-v, self.loose(D.lay(c)))
        self.add(-v, self.v('E', D.prev[c], c))
        self.add(-v, self.angle(*self.bends(c)))
        ways = []
        for e in self.earlier(c):
            w = self.new()
            for x in (self.v('E', c, e), self.v('E', c, D.prev[e]), self.angle(*self.bends(e))):
                self.add(-w, x)
            if self.v('V', e):
                self.add(-w, -self.v('V', e))
            ways.append(w)
        self.add(-v, *ways)

    def number_facts(self, c):                                                          # F10 and F11
        D, f, q = self.D, self.D.region[c], self.D.at[c]
        S, alone = D.sides_of(f), D.next[c] == c
        for o in S:
            j, s = self.v('J', o, c), self.v('S', o, c)
            self.add(-s, j)
            if alone:
                for p in S:
                    self.add(-self.v('E', o, p), -s, self.v('S', p, c))
            elif D.lay(c) == 1 or D.isolated(q, 1):
                self.add(s, -j)
            else:                            # not counted if it is an apex at this corner and also an apex at q in layer 1
                there = self.either([self.v('X', o, x) for x in D.sides if D.lay(x) == 1 and q in (D.at[x], D.at[D.next[x]])])
                here = self.either([self.v('E', o, c), self.v('E', o, D.prev[c])])
                self.add(-s, -here, -there)
                self.add(s, -j, self.both(here, there))
        first = []                           # one side for each apex counted at c
        for i, o in enumerate(S):
            x = self.new()
            equal = [self.v('E', o, p) for p in S[:i]]
            self.add(-x, self.v('S', o, c))
            for e in equal:
                self.add(-x, -e)
            self.add(x, -self.v('S', o, c), *equal)
            first.append(x)
        most = 5 if alone else 3
        more = [self.v('P', c, k) for k in range(1, most + 1)]
        for a, b in zip(more, more[1:]):
            self.add(-b, a)
        self.add(-more[0], self.v('U', f))
        self.add(-more[0], -self.v('A', f))
        if not alone:
            self.add(-more[0], -self.v('E', D.prev[c], c))
        out = self.numbers(first + more)
        for k in range(1, 6):
            self.names['K', c, k] = out[k - 1] if k <= len(out) else self.false()
            if k > most:
                self.names['P', c, k] = self.false()
        if len(out) > 5:
            self.add(-out[5])

    def false(self):
        x = self.new()
        self.add(-x)
        return x

    def numbers(self, xs):
        """Variables for: at least 1, ..., at least 6 of xs hold."""
        row = []
        for x in xs:
            old, row = row, [self.new() for _ in range(min(len(row) + 1, 6))]
            for k in range(len(row)):        # at least k + 1 now: at least k + 1 before, or at least k before and x
                a, b = old[k:k + 1], old[k - 1:k] if k else []
                self.clauses += [[row[k], -y] for y in a] + [[row[k], -x] + [-y for y in b], [-row[k], x] + a] + [[-row[k], y] + a for y in b]
        return row

    def common_facts(self, c, d):                                                       # F15 and F16
        D, both = self.D, self.v('C', c, d)
        b = self.v('B', c, d)                # every further neighbour at c is counted at d, too
        p, q = [[self.names['P', e, k] for k in range(1, 6)] for e in (c, d)]
        self.add(-both, p[0])
        self.add(b, p[0])
        self.add(-b, -p[0], both)
        for k in range(5):
            self.add(-b, -p[k], q[k])
        f = D.region[c]
        home = [w for w in D.walks[f] if c in w][0]
        if not self.real and c < d and d in home and all(len(w) == 1 for w in D.walks[f] if w is not home):
            i, j = home.index(c), home.index(d)
            self.add(-b, -self.v('B', d, c), -self.names['K', c, 5], -self.names['K', d, 5],
                     *(self.v('U', g) for g in range(len(D.layer)) if g != f and D.layer[g] == D.layer[f]),
                     *(-self.v('E', a, b) for part in (home[i:j], home[j:] + home[:i]) for a, b in zip(part, part[1:])))

    def degree_facts(self, q):                                                          # F14
        D, xs = self.D, []
        for c in D.corners:
            if D.at[c] == q:
                v = self.v('V', c)
                xs += [self.names['K', c, k] if v is None or k > 1 else self.both(self.names['K', c, 1], -v) for k in range(1, 6)]
        out = self.numbers(xs)
        for k in range(1, 7):
            self.names['T', q, k] = out[k - 1]
        self.add(-out[5])
        if self.real:
            return
        self.add(out[3])
        alone = [D.isolated(q, l) for l in (0, 1)]
        if not any(alone):
            self.add(out[4])
        for c in D.sides:
            if D.at[c] == q and any(alone):
                self.add(out[4], -self.v('U', D.region[c]))


class Reduction:
    def __init__(self, D, F, solver, line):
        self.D, self.F, self.solver = D, F, solver
        left, right = line.split('|')
        t = left.split()
        self.premises = []                   # literals
        self.same = nx.Graph()
        self.same.add_nodes_from(D.sides)
        while t:
            k = t.pop(0)
            a = int(t.pop(0))
            b = None if k in 'Uu' else int(t.pop(0))
            x = F.names[('E', min(a, b), max(a, b)) if k in 'Ee' else ('C', min(a, b), max(a, b)) if k in 'Cc' else
                        ('X', a, b) if k in 'Xx' and D.lay(a) == 0 else ('X', b, a) if k in 'Xx' else (k.upper(), a, b)]
            self.premises.append(x if k.isupper() else -x)
            if k in 'EX':
                self.same.add_edge(a, b)
        t = right.split()
        self.named, self.links, self.chords = [], [], []
        while t:
            k = t.pop(0)
            n = {'A': 3, 'G': 3, 'M': 3, 'L': 2, 'C': 3}[k]
            x, t = tuple(map(int, t[:n])), t[n:]
            if k == 'L':
                self.links.append(x)
            elif k == 'C':
                self.chords.append(x)
            else:
                self.named.append((k,) + x)
        self.near = [{q for q in range(8) if z[3] >> q & 1} for z in self.named]
        for kind, a, b, _ in self.named:
            if kind == 'A' and a >= 0 and b >= 0:
                self.same.add_edge(a, b)     # names_fine checks this
        self.memo = {}
        possible, forced = solver.propagate(assumptions=self.premises)
        self.forced = set(forced) if possible else None

    def implied(self, *clause):
        """Do the premises and the facts imply that one of these literals holds?"""
        if self.forced is None or not self.forced.isdisjoint(clause):
            return True
        if clause not in self.memo:
            self.memo[clause] = not self.solver.solve(assumptions=self.premises + [-x for x in clause])
        return self.memo[clause]

    def places(self, z, l):
        """The sides in layer l that are known to have the apex z."""
        _, a, b, _ = self.named[z]
        start = a if a >= 0 else b
        return [o for o in nx.node_connected_component(self.same, start) if self.D.lay(o) == l]

    def region(self, z, l):
        """The region in layer l in which the vertex z is known to lie, or None."""
        D = self.D
        if self.named[z][0] != 'A':
            c = self.named[z][1]
            return D.region[c] if D.lay(c) == l else None
        p = self.places(z, l)
        return D.region[p[0]] if p else None

    def regions(self, z, l):
        D, F = self.D, self.F
        if self.region(z, l) is not None:
            return [self.region(z, l)]
        some = self.places(z, 1 - l)[0] if self.named[z][0] == 'A' else None
        return [g for g in range(len(D.layer)) if D.layer[g] == l and not self.implied(-F.v('U', g)) and
                not (some is not None and self.implied(-F.v('R', some, g)))]

    def empty(self, c):
        return self.implied(-self.F.names['K', c, 1])

    def counted_in(self, z, q, l):
        """Is the apex z known to be counted at a corner of q in layer l?"""
        D, F = self.D, self.F
        return any(self.implied(*(F.v('S', o, c) for c in D.of(D.region[o]) if D.at[c] == q)) for o in self.places(z, l)[:1])

    # Rule 1
    def names_fine(self):
        D, F = self.D, self.F
        self.apart = {c: set() for c in D.corners}                       # apexes that must differ from the vertices named at c
        self.chosen = {}
        for z, (kind, a, b, _) in enumerate(self.named):
            if kind == 'A':
                assert a < 0 or D.lay(a) == 0
                assert b < 0 or D.lay(b) == 1
                o = a if a >= 0 else b
                if not self.implied(F.v('U', D.region[o])):
                    return 'an apex that perhaps does not exist'
                if a >= 0 and b >= 0 and not self.implied(F.v('X', a, b)):
                    return 'two places with different apexes'
                for q in self.near[z]:
                    if not self.implied(*(F.names['N', p, q] for l in (0, 1) for p in self.places(z, l)[:1])):
                        return 'not a neighbour'
            elif not self.near[z] <= {D.at[a]}:
                return 'a neighbour of another vertex'
        for z, w in itertools.combinations(range(len(self.named)), 2):
            for q in self.near[z] & self.near[w]:
                if not self.differ(z, w, q):
                    return 'two equal neighbours'
        for l, z, w in self.chords:
            if not self.ends_differ(l, z, w):
                return 'a chord with equal ends'
        for c in D.corners:
            here = [z for z, x in enumerate(self.named) if x[0] != 'A' and x[1] == c]
            if not here:
                continue
            kinds = {self.named[z][0] for z in here}
            if len(kinds) > 1 or len({self.named[z][2] for z in here}) < len(here):
                return 'unclear names at a corner'
            if any(z in self.chosen for z in here) and len(here) > 1:
                return 'two conditions on one choice'
            number = len(here) + (len(self.apart[c]) if kinds == {'G'} else 0)
            if number > 5 or not self.implied(F.names['K' if kinds == {'G'} else 'P', c, number]):
                return 'too few neighbours'

    def differ(self, z, w, q):
        D, F = self.D, self.F
        if self.named[z][0] == 'A' and self.named[w][0] == 'A':
            if self.unequal(z, w):
                return True
            return any(self.counted_in(z, q, l) and self.counted_in(w, q, 1 - l) for l in (0, 1))
        if self.named[w][0] == 'A':
            z, w = w, z
        kind, d = self.named[w][:2]
        if self.named[z][0] == 'A':
            r = self.region(z, D.lay(d))
            if r is None:                    # then z must be counted in the other layer
                return self.counted_in(z, q, 1 - D.lay(d))
            return r != D.region[d] or self.beside(z, w)
        c = self.named[z][1]
        if c == d or D.region[c] != D.region[d] or 'M' in (kind, self.named[z][0]):
            return True
        # counted at two corners of q in one region: equal only if one of them is virtual; then all sides at both have the same apex
        lits = [-F.v('E', o, p) for o in (c, D.prev[c]) for p in (d, D.prev[d])]
        return self.implied(*lits) or all(F.v('V', e) is None or self.implied(-F.v('V', e), *lits) for e in (c, d))

    def unequal(self, z, w):
        D, F = self.D, self.F
        for l in (0, 1):
            a, b = self.region(z, l), self.region(w, l)
            if a is not None and b is not None:
                return a != b or self.implied(-F.v('E', self.places(z, l)[0], self.places(w, l)[0]))
        l = 0 if self.places(z, 0) else 1
        return self.implied(-F.v('X', self.places(z, l)[0], self.places(w, 1 - l)[0]))

    def beside(self, a, g):
        """The apex a of a side of this region and the vertex g named at a corner of it."""
        kind, c = self.named[g][:2]
        o = [o for o in self.places(a, self.D.lay(c)) if self.D.region[o] == self.D.region[c]][0]
        if kind == 'G' and not self.implied(-self.F.v('S', o, c)):
            self.apart[c].add(a)
        return True

    def ends_differ(self, l, z, w):
        D, F = self.D, self.F
        for x in (z, w):
            if self.named[x][0] != 'A' and D.lay(self.named[x][1]) != l:
                return False
        a, b = self.region(z, l), self.region(w, l)
        if a is None or b is None or a != b:
            return True                      # if a region is not known, rule 3 excludes that both lie in the same one
        if self.named[z][0] == 'A' and self.named[w][0] == 'A':
            return self.unequal(z, w)
        if self.named[w][0] == 'A':
            z, w = w, z
        if self.named[z][0] == 'A':
            return self.beside(z, w)
        c, d = self.named[z][1], self.named[w][1]
        if c == d:
            return True
        if (self.named[z][0], self.named[w][0]) != ('M', 'M') or D.at[c] == D.at[d]:
            return False
        if self.implied(-F.v('C', c, d)):
            return True
        for x, e, g in ((z, c, d), (w, d, c)):                           # x is a further neighbour at e that is not counted at g
            if self.chosen.get(x, g) == g and self.implied(-F.v('B', e, g)):
                self.chosen[x] = g
                return True
        return False

    # Rule 2
    def links_fine(self):
        D, F = self.D, self.F
        for u, x in self.links:
            if self.named[u][0] != 'A':
                return 'a link from a vertex that is not an apex'
            for l in (0, 1):
                p = self.places(u, l)
                if p:
                    if not self.implied(-F.names['N', p[0], x]):
                        return 'a link to a neighbour'
                elif not all(self.empty(c) for g in self.regions(u, l) for c in D.of(g) if D.at[c] == x):
                    return 'a link to a neighbour'

    # Rule 3
    def drawable(self, l):
        D, F, M = self.D, self.F, nx.Graph()
        source, active, new = {}, set(), itertools.count()
        for u, x in self.links:
            if x in source:
                return 'two links to one vertex'
            source[x] = u
        for k, z, w in self.chords:
            if k == l:
                M.add_edge(z, w)
        open_corners = {c for c in D.corners if D.lay(c) == l and D.at[c] in source and not self.empty(c)}
        active = set(M) | {source[D.at[c]] for c in open_corners}
        M.add_nodes_from(active)
        wheels = []
        for f in range(len(D.layer)):
            for walk in D.walks[f] if D.layer[f] == l else []:
                rim = []
                for c in walk:
                    here = sorted((x[2], z) for z, x in enumerate(self.named) if x[0] != 'A' and x[1] == c and z in active)
                    points = [z for _, z in here]
                    if c in open_corners:    # groups before, between and after the named neighbours
                        groups = [('group', next(new)) for _ in range(len(points) + 1)]
                        points = [y for pair in zip(groups, points) for y in pair] + groups[-1:]
                        M.add_edges_from((source[D.at[c]], y) for y in points)
                    rim += points
                    rim += [z for z, x in enumerate(self.named) if x[0] == 'A' and x[1 + l] == c and z in active]
                if not rim:
                    continue
                hub = ('hub', next(new))
                if len(rim) <= 3:
                    M.add_edges_from((hub, y) for y in rim)
                else:
                    circle = [('rim', next(new)) for _ in rim]
                    nx.add_cycle(M, circle)
                    M.add_edges_from((hub, r) for r in circle)
                    M.add_edges_from(zip(circle, rim))
                wheels.append((hub, f))
        if any(u == v for u, v in M.edges()):
            return 'a loop'
        if not nx.check_planarity(M)[0]:
            return 'not planar'
        part = {y: i for i, K in enumerate(nx.connected_components(M)) for y in K}
        placed = {z for z in active if (self.named[z][1 + l] >= 0 if self.named[z][0] == 'A' else D.lay(self.named[z][1]) == l)}
        free = sorted(active - placed)
        for choice in itertools.product(*(self.regions(z, l) for z in free)):
            T = nx.MultiGraph()
            T.add_edges_from((part[h], ('region', f)) for h, f in wheels)
            T.add_edges_from((part[z], ('region', f)) for z, f in zip(free, choice))
            if len(T) and T.number_of_edges() != len(T) - nx.number_connected_components(T):
                return 'a cycle of parts and regions'

    # Rule 4
    def colours_fine(self):
        D, n = self.D, len(self.named)
        touch = [set(s) for s in self.near]
        for z, (kind, a, b, _) in enumerate(self.named):
            if kind == 'A':
                for o in (a, b):
                    if o >= 0:
                        touch[z] |= {D.at[o], D.at[D.next[o]]}
        chords = {frozenset(c[1:]) for c in self.chords}
        order = sorted(range(n), key=lambda z: -len(self.near[z]))

        def search(vertices, allowed, colour=()):
            """Is there a colouring of these vertices, one after another?"""
            if len(colour) == len(vertices):
                return True
            fresh = max(colour, default=0) + 1
            return any(allowed(vertices, colour + (k,)) and search(vertices, allowed, colour + (k,)) for k in range(fresh + 1))

        starts = {u for u, _ in self.links}

        def type_b(vertices, colour):        # 0: not in D
            z, k = vertices[len(colour) - 1], colour[-1]
            if k > 4 or k and z in starts:
                return False
            if k and any(m == k and frozenset((z, w)) in chords for w, m in zip(vertices, colour)):
                return False
            for q in self.near[z]:
                seen = [m for w, m in zip(vertices, colour) if q in self.near[w]]
                if len(seen) - len(set(seen) - {0}) > 1:
                    return False
            return True

        if search(order, type_b):
            return 'a colouring of type b'
        for x in range(8):
            if any(y != x and touch[u] - {x} for u, y in self.links):
                continue                     # the colour of u would be in C and not in C
            inside = [z for z in order if touch[z] - {x}]

            def type_a(vertices, colour):    # the five colours of C are 1, ..., 5
                z, k = vertices[len(colour) - 1], colour[-1]
                if not 1 <= k <= 5:
                    return False
                for w, m in zip(vertices[:len(colour) - 1], colour):
                    if m == k and (frozenset((z, w)) in chords or (self.near[z] & self.near[w]) - {x} or
                                   any((u, y) == (z, x) and x in self.near[w] or (u, y) == (w, x) and x in self.near[z] for u, y in self.links)):
                        return False
                return True

            if search(inside, type_a):
                return 'a colouring of type a'

    def fault(self):
        return self.names_fine() or self.links_fine() or self.drawable(0) or self.drawable(1) or self.colours_fine()


def control(name):
    with gzip.open(name, 'rt') as f:
        lines = f.read().splitlines()
    good = 0
    for i in range(0, len(lines), 2):
        F = Facts(Drawing(lines[i]), True, True)
        t = lines[i + 1].split()
        for kind, a, b, x in zip(t[::4], *(map(int, t[r::4]) for r in (1, 2, 3))):
            if kind == 'C':                  # the vertex a has b counted neighbours
                F.clauses += [[F.names['T', a, k] * (1 if k <= b else -1)] for k in range(1, 7)]
            else:
                y = F.loose(0) if kind == 'L' else F.names['J', a, b] if kind == 'A' else F.names[kind, a, b or None if kind == 'U' else b]
                F.clauses.append([y if x else -y])
        with Solver(name='glucose4', bootstrap_with=F.clauses) as solver:
            good += solver.solve()
    print(f'true placements accepted: {good} of {len(lines) // 2}')
    return 2 * good != len(lines)


def check(line, records):
    """None if all reductions are correct and the drawing is refuted, otherwise what is wrong"""
    D = Drawing(line)
    F = Facts(D, any(t in 'PpBbCc' for r in records for t in r.split('|')[0].split() if t.isalpha()))
    with Solver(name='glucose4', bootstrap_with=F.clauses) as solver, Solver(name='minisat22', bootstrap_with=F.clauses) as last:
        assert solver.solve(), 'the facts contradict each other without any reduction'
        for r in records:
            R = Reduction(D, F, solver, r)
            why = R.fault()
            if why:
                return f'REFUSED: {why}: {r.strip()}'
            last.add_clause([-x for x in R.premises])
        return 'NOT REFUTED' if last.solve() else None


def one(job):
    number, line, records = job
    start = time.time()
    why = check(line, records)
    print(f'drawing {number}:', why or f'{len(records)} reductions checked, refuted, {time.time() - start:.0f} s', flush=True)
    return why is None, len(records)


def blocks(lines):
    """the drawings that are refuted in an output of search_k8, with their reductions"""
    for line in lines:
        word = line.split()
        if word and word[0] == 'D':
            records = []
            for line in lines:
                if '|' not in line:
                    break
                records.append(line)
            if line.strip() == 'PROVED':
                yield int(word[1]), records


def sample(folder, count):
    place = {}
    for name in glob.glob(os.path.join(folder, 'pieces', '*.txt')):
        with open(name) as f:
            place.update({int(w[0]): name[:-3] + 'gz' for w in map(str.split, f) if w[1:2] == ['ok']})
    for number in random.sample(sorted(place), count):
        with gzip.open(place[number], 'rt') as f:
            yield next(b for b in blocks(f) if b[0] == number)


def main():
    if sys.argv[1] == '-t':
        return control(sys.argv[2])
    if os.path.isdir(sys.argv[1]):
        name, found = os.path.join(sys.argv[1], 'drawings.txt'), sample(sys.argv[1], int(sys.argv[2]))
    else:
        name, found = sys.argv[1], blocks(sys.stdin)
    with open(name) as f:
        drawings = f.read().splitlines()
    begin = time.time()
    with multiprocessing.Pool() as pool:
        results = list(pool.imap_unordered(one, ((n, drawings[n], r) for n, r in found)))
    good = [n for fine, n in results if fine]
    print(f'{len(good)} of {len(results)} drawings refuted again, {sum(good)} reductions, {time.time() - begin:.0f} s')
    return len(good) != len(results)


if __name__ == '__main__':
    sys.exit(main())
