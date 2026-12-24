#!/usr/bin/env python3
"""Checks the computer part of the proof in README.md: a smallest counterexample contains no chain of four K4s.

The chain has the bags A = 0-3, Q1 = 4-7, Q2 = 8-11, B = 12-15.  Every bag is a K4 and consecutive bags are completely
joined.  Every vertex q of Q = Q1 + Q2 has exactly one further neighbour.  Cases:

  00   all further neighbours lie outside the chain.  They get the numbers q + 12.
  10   the further neighbour of vertex 8 is vertex 0, and those of Q1 lie outside the chain.
  11   the further neighbour of vertex 8 is vertex 0, and that of vertex 4 is vertex 12.

A split puts every edge in layer 1 or layer 2.  A cut consists of a set of edges for layer 1 and one for layer 2.  It says
that no split of a counterexample contains the first set in layer 1 and the second in layer 2.  Kinds of cuts:

  K    one set is empty and the other is a nonplanar graph
  C    Q can be contracted into A and B, separately in each layer, so that every 11-colouring of the result extends to Q
  S    the same with the star rule of README.md

The certificate lists cuts together with symmetries of the chain.  Every cut is checked from its definition.  Then a SAT
solver confirms that no split avoids all the cuts and their listed images.

  python3 check_chain.py lemma              the list-colouring lemma, by going through all colourings
  python3 check_chain.py cuts [CASE]        every cut in the certificate
  python3 check_chain.py solve [CASE]       the contradiction
  python3 check_chain.py control            real splits of the chain: they pass all conditions except C and S
  python3 check_chain.py dimacs CASE FILE   writes the formula, for another solver
"""
import gzip
import itertools
import os
import random
import sys
import time

import networkx as nx
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

HERE = os.path.dirname(os.path.abspath(__file__))
CASES = ("00", "10", "11")
A, Q1, Q2, B = range(4), range(4, 8), range(8, 12), range(12, 16)
Q = range(4, 12)
PERMS = list(itertools.permutations(range(4)))


def graph(case):
    """The edges of the case, in the order of the variables."""
    edges = [(u, v) for u, v in itertools.combinations(range(16), 2) if v // 4 - u // 4 <= 1]
    edges += [(0, 8)] if case[0] == "1" else []
    edges += [(4, 12)] if case[1] == "1" else []
    edges += [(q, q + 12) for q in Q1 if case[1] == "0"] + [(q, q + 12) for q in Q2 if case[0] == "0"]
    return edges


# ---------------------------------------------------------------- when does a colouring extend to Q?

def may_fail(case, equal, seen_a, seen_b):
    """equal: the pairs (a, b) of A x B with the same colour.  seen_a: vertices of A adjacent to a further neighbour of Q2,
    seen_b: vertices of B adjacent to a further neighbour of Q1.  True if some such colouring might not extend to Q."""
    if len(equal) <= 1:
        return False
    if len(equal) == 4:
        return True
    a_free = set(A) - {a for a, _ in equal} - seen_a
    b_free = set(B) - {b for _, b in equal} - seen_b
    if case[0] == "1":
        a_free &= {0}                                    # the further neighbour of vertex 8 is vertex 0
    if case[1] == "1":
        b_free &= {12}
    if len(equal) == 2:
        return bool(a_free and b_free)
    return bool(a_free or b_free or case == "00")


def always_extends(case, pairs, seen_a, seen_b, memo={}):
    """pairs: the pairs (a, b) known to be adjacent."""
    key = case, frozenset(pairs), frozenset(seen_a), frozenset(seen_b)
    if key not in memo:
        memo[key] = not any(may_fail(case, list(zip(rows, cols)), seen_a, seen_b)
                            for r in (2, 3, 4) for rows in itertools.combinations(A, r)
                            for cols in itertools.permutations(B, r) if not any(p in pairs for p in zip(rows, cols)))
    return memo[key]


def check_lemma():
    """Compares may_fail with Hall's condition, for all colours of A, B and the further neighbours up to renaming."""
    count = 0
    for same in range(5):
        alpha, beta = {1, 2, 3, 4}, set(range(5 - same, 9 - same))                         # colours of A and B
        assert len(alpha & beta) == same
        four = list(itertools.combinations_with_replacement(range(1, 12), 4))
        # colours seen from outside Q by the four vertices of Q1, and by those of Q2
        left = [(c, [alpha | {x} for x in c]) for c in four]
        right = [(c, [beta | {x} for x in c]) for c in four]
        cap = lambda sets: frozenset.intersection(*map(frozenset, sets))
        L = [(c, cap(s), [cap(s[:i] + s[i + 1:]) for i in range(4)]) for c, s in left]
        R = [(c, cap(s), [cap(s[:i] + s[i + 1:]) for i in range(4)]) for c, s in right]
        for c, l, l3 in L:
            for d, r, r3 in R:
                # Hall's condition can only fail for seven or eight vertices: every vertex has at least six colours
                hall = len(l & r) <= 3 and all(len(x & r) <= 4 for x in l3) and all(len(l & x) <= 4 for x in r3)
                a_common = len(set(d)) == 1 and d[0] in alpha - beta
                b_common = len(set(c)) == 1 and c[0] in beta - alpha
                outside = len(set(c + d)) == 1 and c[0] not in alpha | beta
                fails = same == 4 or same == 3 and (a_common or b_common or outside) or same == 2 and a_common and b_common
                assert fails == (not hall), (same, c, d)
                count += 1
    print(f"lemma: {count} colourings, the description of the failures is right")


# ---------------------------------------------------------------- the cuts

def branch_maps(edges):
    """All ways to attach vertices of Q to vertices of A and B along the given edges, as far as possible.
    A map sends every attached vertex, and every vertex of A and B, to a vertex of A or B."""
    out, seen = [], set()
    stack = [{t: t for t in (*A, *B)}]
    while stack:
        f = stack.pop()
        key = frozenset(f.items())
        if key in seen:
            continue
        seen.add(key)
        steps = {(v, f[u]) for x, y in edges for u, v in ((x, y), (y, x)) if u in f and v not in f and v < 16}
        if not steps:
            out.append(f)
        stack += [{**f, v: t} for v, t in steps]
    return out


def is_c_cut(case, E, one, two):
    one, two = [E[i] for i in one], [E[i] for i in two]
    rest = [e for e in E if e not in one and e not in two]

    def gain(f, e):
        """What the edge e gives after the contraction f: a pair (a, b), or a vertex that sees a further neighbour."""
        u, v = e
        if v >= 16:
            t = f.get(u)
            return t if t is not None and (t in B if u in Q1 else t in A) else None
        s, t = sorted((f.get(u, 99), f.get(v, 99)))
        return (s, t) if s in A and t in B else None
    for f in branch_maps(one):
        sure = {gain(f, e) for e in one}
        for g in branch_maps(two):
            got = sure | {gain(g, e) for e in two}
            got |= {gain(f, e) for e in rest if gain(f, e) == gain(g, e)}                  # whatever layer e is in
            pairs = {x for x in got if isinstance(x, tuple)}
            single = {x for x in got if isinstance(x, int)}
            if always_extends(case, pairs, single & set(A), single & set(B)):
                return True
    return False


def is_s_cut(E, one, two):
    """The star rule: see README.md."""
    for alpha, beta in ((one, two), (two, one)):
        L, M = nx.Graph([E[i] for i in alpha]), nx.Graph([E[i] for i in beta])
        L.add_nodes_from(range(16)), M.add_nodes_from(range(16))
        for ends, near, far in ((A, Q1, B), (B, Q2, A)):
            for r in near:
                if not all(L.has_edge(r, a) for a in ends):
                    continue
                for C in nx.connected_components(L.subgraph(set(Q) - {r})):
                    if any(L.has_edge(r, c) for c in C) and any(q in near and L.has_edge(q, q + 12) for q in C):
                        for D in nx.connected_components(M.subgraph(Q)):
                            hit = [b for b in far if any(L.has_edge(b, c) for c in C) and any(M.has_edge(b, d) for d in D)]
                            if len(hit) >= 2 and all(any(M.has_edge(a, d) for d in D) for a in ends):
                                return True
    return False


def check_cut(case, E, kind, one, two):
    if set(one) & set(two):
        return False
    if kind == "K":
        return (not one or not two) and not nx.check_planarity(nx.Graph([E[i] for i in one or two]))[0]
    return is_c_cut(case, E, one, two) if kind == "C" else is_s_cut(E, one, two)


def certificate(case):
    """Lines: kind, edges of layer 1, edges of layer 2, codes of the symmetries to be applied."""
    with gzip.open(os.path.join(HERE, "cuts.txt.gz"), "rt") as f:
        for line in f:
            name, kind, one, two, codes = line.rstrip("\n").split(";")
            if name == case:
                yield kind, *([int(x) for x in s.split()] for s in (one, two)), codes.split()


def symmetry(case, code):
    """A permutation of the vertices that maps the case to itself, and whether the layers are swapped."""
    x, swap = divmod(int(code, 36), 2)
    x, flip = divmod(x, 2)
    inner = []
    for _ in range(4):
        x, i = divmod(x, 24)
        inner.append(PERMS[i])
    p = [4 * (3 - b if flip else b) + inner[b][i] for b in range(4) for i in range(4)]
    p += [p[q] + 12 for q in Q]
    return p, swap


def check_cuts(case):
    start, E, count = time.time(), graph(case), {}
    for kind, one, two, _ in certificate(case):
        assert check_cut(case, E, kind, one, two), (case, kind, one, two)
        count[kind] = count.get(kind, 0) + 1
    print(f"case {case}: all cuts are right: {count}, {time.time() - start:.0f} s", flush=True)


# ---------------------------------------------------------------- the formula

def generators(case):
    """Symmetries used for choosing one split from each class."""
    out = []
    for b in range(4):
        special = case[0] == "1" and b in (0, 2) or case[1] == "1" and b in (1, 3)
        for i, j in itertools.combinations(range(1 if special else 0, 4), 2):
            p = list(range(16))
            p[4 * b + i], p[4 * b + j] = 4 * b + j, 4 * b + i
            out.append(p)
    if case[0] == case[1]:
        out.append([4 * (3 - v // 4) + v % 4 for v in range(16)])
    return [p + [p[q] + 12 for q in Q] for p in out]


def base_clauses(case):
    """Euler's formula and the choice of the first split in each class.  Variable i + 1: edge i is in layer 1."""
    E = graph(case)
    index = {e: i for i, e in enumerate(E)}
    index.update({(v, u): i for (u, v), i in list(index.items())})
    top, clauses = len(E), []
    for lo, hi in ((0, 16), (0, 8), (4, 12), (8, 16), (0, 12), (4, 16)):
        inside = [i + 1 for i, (u, v) in enumerate(E) if lo <= u and v < hi]
        for sign in (1, -1):
            card = CardEnc.atmost([sign * x for x in inside], 3 * (hi - lo) - 6, top_id=top, encoding=EncType.seqcounter)
            top = max(top, card.nv)
            clauses += card.clauses
    # Read a split as a word with letters false < true.  In every class, which includes swapping the layers, take the first
    # word x.  Then x <= p(x) for every symmetry p.  And x is at most its complement, so its first letter is false.
    clauses.append([-1])
    for p in generators(case):
        same = None                                                          # true if all earlier letters agree
        for i, (u, v) in enumerate(E):
            a, b = i + 1, index[p[u], p[v]] + 1
            if a == b:
                continue
            pre = [] if same is None else [-same]
            clauses.append(pre + [-a, b])
            top += 1
            clauses += [pre + [top, a, b], pre + [top, -a, -b]]
            same = top
    return E, index, clauses


def images(case, E, index, one, two, codes):
    for code in codes:
        p, swap = symmetry(case, code)
        s = [index[p[E[i][0]], p[E[i][1]]] + 1 for i in one]                 # fails if p is not a symmetry of the case
        t = [index[p[E[i][0]], p[E[i][1]]] + 1 for i in two]
        yield [x for x in t] + [-x for x in s] if not swap else [x for x in s] + [-x for x in t]


def is_symmetry(case, codes):
    E = set(graph(case))
    for code in codes:
        p, _ = symmetry(case, code)
        assert {tuple(sorted((p[u], p[v]))) for u, v in E} == E, "not a symmetry"


def formula(case):
    """All clauses of the case, and the number of cuts with their images."""
    E, index, clauses = base_clauses(case)
    start, used = len(clauses), set()
    for _, one, two, codes in certificate(case):
        used.update(codes)
        clauses += images(case, E, index, one, two, codes)
    is_symmetry(case, used)
    return clauses, len(clauses) - start


def solve(case, name="cadical153"):
    start = time.time()
    clauses, count = formula(case)
    result = Solver(name=name, bootstrap_with=clauses).solve()
    print(f"case {case}: {count} cuts with their images, " + ("no split is left" if not result else "FAILED, a split is left")
          + f", {time.time() - start:.0f} s", flush=True)
    return not result


def write_dimacs(case, path):
    """For an external solver and proof checker."""
    clauses, _ = formula(case)
    with open(path, "w") as f:
        f.write(f"p cnf {max(abs(x) for c in clauses for x in c)} {len(clauses)}\n")
        f.writelines(" ".join(map(str, c)) + " 0\n" for c in clauses)


# ---------------------------------------------------------------- control

def first_in_class(E, index, word):
    """The first word of the class of a split (case 00), going through all 1,327,104 symmetries."""
    import numpy as np
    inner = np.array(PERMS)
    table = np.zeros((24, 24), dtype=np.int64)
    for (u, v), i in index.items():
        table[u, v] = i
    U, V = np.array(E).T
    c, d = (x.ravel() for x in np.meshgrid(range(24), range(24), indexing="ij"))
    best = None
    for flip in (False, True):
        place = [4 * (3 - bag if flip else bag) for bag in range(4)]
        for a, b in itertools.product(range(24), repeat=2):
            p = np.empty((len(c), 24), dtype=np.int64)
            p[:, 0:4], p[:, 4:8], p[:, 8:12], p[:, 12:16] = inner[a], inner[b], inner[c], inner[d]
            p[:, :16] += np.repeat(place, 4)
            p[:, 16:] = p[:, 4:12] + 12
            words = word[table[p[:, U], p[:, V]]]
            for w in (words, 1 - words):
                k = np.packbits(w.astype(np.uint8), axis=1)
                high = k[:, :8].copy().view(">u8").ravel()
                few = np.flatnonzero(high == high.min())
                low = k[few, 8].astype(int) << 8 | k[few, 9]
                x = tuple(int(y) for y in w[few[low.argmin()]])
                if best is None or x < best:
                    best = x
    return best


def grow(edges, rng):
    """One random way to attach vertices of Q to A and B along the edges, as far as possible."""
    f = {t: t for t in (*A, *B)}
    while True:
        steps = [(v, f[u]) for x, y in edges for u, v in ((x, y), (y, x)) if u in f and v not in f and v < 16]
        if not steps:
            return f
        v, t = rng.choice(steps)
        f[v] = t


def can_be_contracted(E, layers, rng, tries=20000):
    """Looks for contractions of a given split (case 00) after which every colouring extends."""
    edges = [[E[i] for i in layer] for layer in layers]
    for _ in range(tries):
        pairs, seen = set(), set()
        for part in edges:
            f = grow(part, rng)
            for u, v in part:
                if v < 16 and f.get(u) in A and f.get(v) in B:
                    pairs.add((f[u], f[v]))
                elif v < 16 and f.get(v) in A and f.get(u) in B:
                    pairs.add((f[v], f[u]))
                elif v >= 16 and f.get(u) in (B if u in Q1 else A):
                    seen.add(f[u])
        if always_extends("00", pairs, seen & set(A), seen & set(B)):
            return True
    return False


def control():
    """Real splits.  They satisfy Euler's formula, the choice of the first split and all K cuts.  So the formula does not
    exclude them by mistake.  And a random search finds a contraction, or a use of the star rule, for each of them."""
    import numpy as np
    start = time.time()
    E, index, clauses = base_clauses("00")
    with open(os.path.join(HERE, "splits.txt")) as f:
        splits = [line.strip() for line in f if line.strip()]
    base = Solver(name="cadical153", bootstrap_with=clauses)
    for kind, one, two, codes in certificate("00"):
        if kind == "K":
            for clause in images("00", E, index, one, two, codes):
                base.add_clause(clause)
    rng, star = random.Random(1), 0
    for text in splits:
        word = np.array([int(x == "1") for x in text] + [rng.randrange(2) for _ in range(len(E) - len(text))])
        layers = [[i for i in range(len(E)) if word[i] == s] for s in (1, 0)]
        for layer in layers:
            assert nx.check_planarity(nx.Graph([E[i] for i in layer]))[0]
        first = first_in_class(E, index, word)
        assert base.solve(assumptions=[i + 1 if x else -i - 1 for i, x in enumerate(first)]), "a real split is lost"
        if is_s_cut(E, *layers):
            star += 1
        else:
            assert can_be_contracted(E, layers, rng), "no contraction found"
    print(f"control: {len(splits)} real splits pass all conditions except C and S; the star rule applies to {star}, and a "
          f"contraction was found for the others, {time.time() - start:.0f} s")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    cases = sys.argv[2:] or CASES
    if what == "lemma":
        check_lemma()
    elif what == "cuts":
        for c in cases:
            check_cuts(c)
    elif what == "solve":
        sys.exit(0 if all([solve(c) for c in cases]) else 1)
    elif what == "control":
        control()
    elif what == "dimacs":
        write_dimacs(*sys.argv[2:4])
    else:
        print(__doc__)
