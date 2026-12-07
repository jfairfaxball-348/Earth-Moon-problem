"""Replay the same physical gate seam and exact three-input relation."""
import itertools
import json
from pathlib import Path
import networkx as nx


def drawing(n, edge_pages):
    pages = [{tuple(f) for f in W} for W in edge_pages]
    assert all(len(W) == len(raw) for W, raw in zip(pages, edge_pages))
    assert not pages[0] & pages[1]
    for W in pages:
        assert all(0 <= u < v < n for u, v in W)
        G = nx.Graph(sorted(W))
        G.add_nodes_from(range(n))
        assert nx.check_planarity(G)[0]
    return pages


def word(c, n, k, edges):
    assert len(c) == n and all(type(u) is int and 0 <= u < k for u in c)
    assert all(c[u] != c[v] for u, v in edges)


def eight_colour_exists(n, edges):
    G = nx.Graph(sorted(edges))
    G.add_nodes_from(range(n))
    K = max(nx.find_cliques(G), key=len)
    if len(K) > 8:
        return False
    c = dict(zip(sorted(K), range(8)))
    N = {u: set(G[u]) for u in G}
    def visit():
        if len(c) == n:
            return True
        V = [(u, set(range(8)) - {c[v] for v in N[u] if v in c})
             for u in G if u not in c]
        u, A = min(V, key=lambda p: (len(p[1]), -len(N[p[0]]), p[0]))
        for a in sorted(A):
            c[u] = a
            if visit():
                return True
            del c[u]
        return False
    return visit()


def main():
    p = Path(__file__).with_name('literal-39-204.json')
    d = json.loads(p.read_text())
    n = d['n']
    P = drawing(n, d['pages'] if 'pages' in d else [d['edges_part1'], d['edges_part2']])
    E = set.union(*P)
    assert n == 39 and list(map(len,P)) == [103,101]
    q = d['second_map']
    shared = set(range(21)) & set(q)
    assert len(q)==len(set(q))==21 and set(range(n))==set(range(21))|set(q)
    assert shared==set(d['shared'])=={13,17,19}
    a,b,c = d['inputs']
    h,k = d['bridge']
    assert (a,b,c,h,k)==(19,20,q[20],18,q[18])
    W = drawing(21,d['local_pages'])
    D = {f for f in set.union(*W) if f[1]<19}
    assert len(D)==85 and not eight_colour_exists(19,D)
    assert {u for u,v in set.union(*W) if v in (a,b)}==set(range(19))-{h}
    J, = [tuple(d['gate_edge'])]
    assert J==(13,17) and J in W[1] and J not in W[0]
    pre = [W[0]|{J}, W[1]-{J}]
    G = nx.Graph(sorted(pre[0]))
    ok,R = nx.check_planarity(G)
    assert ok
    F = [set(R.traverse_face(*J)),set(R.traverse_face(*J[::-1]))]
    assert {a} <= F[0] and {h} <= F[1] or {a} <= F[1] and {h} <= F[0]
    def edge(u,v):
        return tuple(sorted((u,v)))
    expected = [U|{edge(q[u],q[v]) for u,v in U} for U in W]
    expected[0].add(edge(h,k))
    assert P==expected
    # The two exact-nine donors each require every hue used in a nine-word.
    # If a=b=c, their common hue can occur only at h in the first donor and
    # only at k in the second. The actual bridge h--k forbids this.
    parts = set()
    for C in d['boundary_words9']:
        word(C,n,9,E)
        parts.add((C[a],C[b],C[c]))
    assert parts=={(0,0,1),(0,1,0),(0,1,1),(0,1,2)}
    word(d['colouring9'],n,9,E)
    print('39 vertices, 204 edges; two planar layers; exact NAE3 on 19,20,38.')


if __name__ == '__main__':
    main()
