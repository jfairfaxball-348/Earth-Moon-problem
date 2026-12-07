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


def e(u,v):return tuple(sorted((u,v)))


def C(V):return {e(u,v)for u,v in itertools.combinations(V,2)}


def main():
    D=Path(__file__).parent
    z=json.loads((D/'literal-quiet-seam.json').read_text())
    W=drawing(21,z['base_pages']);P=drawing(21,[z['edges_part1'],z['edges_part2']])
    p,q=z['inputs'];s,t=z['outputs'];bridge=e(s,t)
    assert P==[W[0],W[1]|{bridge}] and len(set.union(*P))==103
    G=nx.Graph(sorted(W[0]));G.add_nodes_from(range(21))
    assert not nx.has_path(G,s,t)
    E=set.union(*W);V=set(range(19))
    D0={f for f in E if set(f)<=V}
    assert len(D0)==85 and not eight_colour_exists(19,D0)
    assert {u for u in V if e(u,p) in E or e(u,q) in E}==V-{s,t}
    word(z['colouring9'],21,9,set.union(*P))

    old=json.loads((D/'../2026-12-07-move-the-grouped-reserve-to-the-q-wing/new-82-471.json').read_text())
    T=old['tile'];F={tuple(f)for f in T['edges']};M=old['maps'][0];E0={tuple(f)for f in old['edges']}
    assert len(M)==len(set(M))==20 and {e(M[u],M[v])for u,v in F}<=E0
    Q=set(range(11))|{19};K={0,19,*range(11,19)}
    assert Q&K=={0,19}
    assert len({f for f in F if set(f)<=Q})==58
    FK={f for f in F if set(f)<=K}
    assert C(K)-FK=={(0,14),(15,19)} and (0,19) in FK
    # Any split of Q into two planar graphs leaves >=28 edges per
    # sheet, so both connect 0 to 19 (disconnected cap 27).
    # On the K sheet without 0--19, contract that outside path up to
    # the required shared edge. Contract 0--19 in both K sheets.
    # Both of the old gaps are now supplied by the other endpoint.
    J={i:0 if i==19 else i for i in K}
    F0={e(J[u],J[v])for u,v in FK if J[u]!=J[v]}
    assert F0==C(K-{19}) and len(F0)==36
    print('Native 21/103 quiet output seam checked; the Q-reserve 82/471 target is closed by the two-sheet hinge contraction.')


if __name__=='__main__':main()
