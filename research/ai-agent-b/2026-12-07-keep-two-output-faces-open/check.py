"""Replay the actual two-input, two-output clause and nine-word relation."""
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
    d=json.loads(Path(__file__).with_name('literal-binary-switch.json').read_text())
    n=d['n'];P=drawing(n,[d['edges_part1'],d['edges_part2']]);B=drawing(n,d['base_pages'])
    E=set.union(*P);Z=set.union(*B);p,q,u,v=d['inputs']+d['outputs'];edge=tuple(d['edge'])
    assert n==21 and (p,q,u,v)==(19,20,6,17) and list(map(len,P))==[51,52]
    assert edge==(u,v) and P==[B[0],B[1]|{edge}] and len(Z)==102
    assert all(nx.check_planarity(nx.Graph(sorted(W|{edge})))[0]for W in B)
    F={tuple(f)for f in d['donor']}
    assert F=={f for f in Z if max(f)<19} and len(F)==85 and not eight_colour_exists(19,F)
    assert {i for i,j in E if j in (p,q)}==set(range(19))-{u,v}
    assert (p,q) not in E
    # The outputs are adjacent, and if the probes agree the donor
    # requires their hue at one of the two outputs. These two necessary
    # conditions leave exactly nine equality partitions of the ports.
    expected=set()
    for t in itertools.product(range(4),repeat=4):
        if t[0]!=0 or any(t[i]>1+max(t[:i])for i in range(1,4)):
            continue
        a,b,c,e=t
        if c!=e and (a!=b or a in (c,e)):expected.add(t)
    seen=set()
    for m in d['words']:
        C=m['word'];word(C,n,9,E)
        t=tuple(C[x]for x in (p,q,u,v));assert t==tuple(m['partition'])
        seen.add(t)
    assert len(expected)==9 and seen==expected
    print('Native 21/103 two-input switch; literal output edge in either layer; all nine allowed patterns replayed.')


if __name__ == '__main__':
    main()
