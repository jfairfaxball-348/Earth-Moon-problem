#!/usr/bin/env python3
"""Extra-pair propagation (ORDER18.md, Lemma X).

Usage: xprop.py CANDIDATES.g6 EXCLUDED.txt OUT.jsonl [--slack S]

Lemma X.  Let G0 be a candidate (complement H0 maximal triangle-free) and let
T0, T1 be sphere triangulations with G0 in T0 u T1.  If a pair x in E(H0) lies in
T0 u T1, then for every maximal triangle-free H' containing H0 - x, the graph
complement(H') is a biplanar graph with alpha <= 2, so H' is isomorphic to one
of the candidates (Lemma M and the completeness of the list), and that
candidate is biplanar.  Hence: if some maximal triangle-free H' containing
H0 - x has Delta(H') >= 9 or alpha(H') >= 9 (complement contains K9), or is
isomorphic to a candidate listed in EXCLUDED.txt, then x lies in neither
triangulation.

For every candidate (of slack S, or all slacks >= 1) and every x in E(H0) this
script tries, for each pair y != x with H0 - x + y triangle-free, the greedy
completion of H0 - x + y (pairs added in lexicographic order while no triangle
appears; such an H' never contains x).  Output per candidate: the excluded
pairs, each with its witness H' (graph6) and reason, and the remaining pairs.
EXCLUDED.txt holds graph6 strings (any labelling) of candidates whose
complements are proved non-biplanar.
"""
import itertools
import json
import sys

import networkx as nx
import pynauty


def cert(H):
    n = H.number_of_nodes()
    adj = {v: [u for u in H[v]] for v in range(n)}
    return pynauty.certificate(pynauty.Graph(n, adjacency_dict=adj))


def complete(H):
    H = H.copy()
    n = H.number_of_nodes()
    for u, v in itertools.combinations(range(n), 2):
        if not H.has_edge(u, v) and not (set(H[u]) & set(H[v])):
            H.add_edge(u, v)
    return H


def alpha(H):
    return max(len(c) for c in nx.find_cliques(nx.complement(H)))


def main():
    cands, excl, outp = sys.argv[1], sys.argv[2], sys.argv[3]
    want = int(sys.argv[sys.argv.index('--slack') + 1]) if '--slack' in sys.argv else None
    index = {}
    for line in open(cands):
        g6 = line.strip()
        if g6:
            index[cert(nx.from_graph6_bytes(g6.encode()))] = g6
    excluded = set()
    for line in open(excl):
        g6 = line.strip()
        if g6:
            c = cert(nx.from_graph6_bytes(g6.encode()))
            assert c in index, 'excluded graph is not a candidate'
            excluded.add(c)
    with open(outp, 'w') as fo:
        for line in open(cands):
            g6 = line.strip()
            if not g6:
                continue
            H = nx.from_graph6_bytes(g6.encode())
            s = H.number_of_edges() - 57
            if s < 1 or (want is not None and s != want):
                continue
            n = H.number_of_nodes()
            done, rest = {}, []
            for x in sorted(tuple(sorted(e)) for e in H.edges()):
                Hx = H.copy()
                Hx.remove_edge(*x)
                wit = None
                for y in itertools.combinations(range(n), 2):
                    if y == x or Hx.has_edge(*y) or set(Hx[y[0]]) & set(Hx[y[1]]):
                        continue
                    Hy = Hx.copy()
                    Hy.add_edge(*y)
                    Hp = complete(Hy)
                    assert not Hp.has_edge(*x)
                    D = max(d for _, d in Hp.degree())
                    if D >= 9 or alpha(Hp) >= 9:
                        wit = (nx.to_graph6_bytes(Hp, header=False).decode().strip(), 'K9: Delta=%d' % D if D >= 9 else 'K9: alpha>=9')
                        break
                    c = cert(Hp)
                    assert c in index, 'completion missing from the candidate list'
                    if c in excluded:
                        wit = (nx.to_graph6_bytes(Hp, header=False).decode().strip(), 'excluded candidate ' + index[c])
                        break
                if wit:
                    done['%d-%d' % x] = wit
                else:
                    rest.append(list(x))
            fo.write(json.dumps({'g6': g6, 's': s, 'pairs': H.number_of_edges(),
                                 'excluded_pairs': done, 'remaining_pairs': rest}) + '\n')
            fo.flush()


if __name__ == '__main__':
    main()
