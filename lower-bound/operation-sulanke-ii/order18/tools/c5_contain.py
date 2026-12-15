#!/usr/bin/env python3
"""Does G0 = complement(H) contain a certified non-biplanar C5 clique blow-up?

Usage: c5_contain.py CANDIDATES.g6 OUT.jsonl [--targets S025|ALL]

A (not necessarily induced) subgraph of G0 isomorphic to C5[b] (17 vertices)
is a vertex v and a partition of V - v into B_0..B_4, |B_p| = b_p, with every
B_p and every B_p u B_{p+1} a clique of G0.  Closed twins of G0 are
interchangeable, so the search assigns to each twin class c a count vector
(x_{c,0..4}, del_c); two different classes that are not adjacent in G0 may not
use equal or cyclically consecutive parts.  Exhaustive backtracking; every hit
is turned into an explicit vertex partition and re-checked edge by edge.

Targets: the sum-17 classes certified non-biplanar in validation/S025 (CLM-0092),
plus, with --targets ALL, the three of CLM-0105 (validation/S027), each in
all 10 dihedral orientations.
"""
import itertools
import json
import sys

import networkx as nx

S025 = [[1, 1, 7, 1, 7], [1, 2, 6, 1, 7], [1, 2, 6, 2, 6], [1, 3, 5, 1, 7], [1, 3, 5, 2, 6], [1, 3, 5, 3, 5],
        [1, 4, 4, 1, 7], [1, 4, 4, 2, 6], [1, 4, 4, 3, 5], [1, 4, 4, 4, 4], [1, 5, 3, 2, 6], [1, 5, 3, 3, 5],
        [1, 6, 2, 2, 6], [2, 2, 5, 3, 5], [2, 3, 4, 2, 6], [2, 3, 4, 4, 4], [2, 5, 2, 6, 2], [3, 3, 3, 3, 5]]
S027 = [[2, 3, 4, 3, 5], [2, 4, 3, 4, 4], [2, 4, 4, 2, 5]]


def orientations(a):
    out = set()
    for r in range(5):
        b = a[r:] + a[:r]
        out.add(tuple(b))
        out.add(tuple(b[::-1]))
    return sorted(out)


def compositions(m, k):
    if k == 1:
        yield (m,)
        return
    for x in range(m + 1):
        for rest in compositions(m - x, k - 1):
            yield (x,) + rest


def find(G0, b):
    """Return (deleted vertex, [B_0..B_4]) or None."""
    nbr = {v: set(G0[v]) | {v} for v in G0}
    cls = {}
    for v in sorted(G0):
        cls.setdefault(frozenset(nbr[v]), []).append(v)
    classes = sorted(cls.values(), key=len, reverse=True)
    k = len(classes)
    adj = [[i == j or classes[j][0] in nbr[classes[i][0]] for j in range(k)] for i in range(k)]
    comp = {m: [c for c in compositions(m, 6) if c[5] <= 1] for m in set(map(len, classes))}
    used = [0] * 5
    choice = [None] * k
    parts_of = [0] * k  # bitmask of parts used by class i

    def conflict(i, mask):
        for j in range(i):
            if not adj[i][j]:
                mj = parts_of[j]
                for p in range(5):
                    if mask >> p & 1 and (mj >> p & 1 or mj >> ((p + 1) % 5) & 1 or mj >> ((p - 1) % 5) & 1):
                        return True
        return False

    remaining = [sum(len(c) for c in classes[i:]) for i in range(k + 1)]

    def rec(i, dels):
        if i == k:
            return dels == 1 and used == list(b)
        if remaining[i] - (1 - dels) != sum(b) - sum(used):
            return False
        for c in comp[len(classes[i])]:
            if dels + c[5] > 1:
                continue
            if any(used[p] + c[p] > b[p] for p in range(5)):
                continue
            mask = sum(1 << p for p in range(5) if c[p])
            if conflict(i, mask):
                continue
            for p in range(5):
                used[p] += c[p]
            choice[i], parts_of[i] = c, mask
            if rec(i + 1, dels + c[5]):
                return True
            for p in range(5):
                used[p] -= c[p]
        parts_of[i] = 0
        return False

    if not rec(0, 0):
        return None
    B = [[] for _ in range(5)]
    dv = None
    for i, c in enumerate(choice):
        vs = list(classes[i])
        for p in range(5):
            for _ in range(c[p]):
                B[p].append(vs.pop())
        if c[5]:
            dv = vs.pop()
    return dv, B


def verify(G0, dv, B, b):
    assert [len(x) for x in B] == list(b)
    allv = sorted([dv] + [v for x in B for v in x])
    assert allv == sorted(G0)
    for p in range(5):
        for u, w in itertools.combinations(B[p] + B[(p + 1) % 5], 2):
            if not G0.has_edge(u, w):
                return False
    return True


def main():
    cands, outp = sys.argv[1], sys.argv[2]
    targets = S025 + (S027 if '--targets' in sys.argv and sys.argv[sys.argv.index('--targets') + 1] == 'ALL' else [])
    tlist = [(tuple(a), o) for a in targets for o in orientations(a)]
    with open(outp, 'w') as fo:
        for line in open(cands):
            g6 = line.strip()
            if not g6:
                continue
            H = nx.from_graph6_bytes(g6.encode())
            G0 = nx.complement(H)
            rec = {'g6': g6, 's': H.number_of_edges() - 57, 'hit': None}
            omega = max(len(c) for c in nx.find_cliques(G0))
            for a, o in tlist:
                if max(o[p] + o[(p + 1) % 5] for p in range(5)) > omega:
                    continue  # C5[o] contains a clique larger than any clique of G0
                r = find(G0, o)
                if r:
                    dv, B = r
                    assert verify(G0, dv, B, o)
                    rec['hit'] = {'certified': 'C5[%s]' % ','.join(map(str, a)), 'orientation': o,
                                  'deleted': dv, 'parts': B,
                                  'source': 'S025' if list(a) in S025 else 'S027'}
                    break
            fo.write(json.dumps(rec) + '\n')
            fo.flush()


if __name__ == '__main__':
    main()
