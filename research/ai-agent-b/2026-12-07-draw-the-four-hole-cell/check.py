"""Replay the actual four-hole cell and its grouped geometry boundary."""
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


def e(u,v):
    return tuple(sorted((u,v)))


def pairs(V):
    return {e(u,v)for u,v in itertools.combinations(V,2)}


def main():
    p=Path(__file__).parent
    q=json.loads((p/'grouped-82-478.json').read_text());T=q['tile']
    n=T['n'];P=drawing(n,[T['edges_part1'],T['edges_part2']]);E=set.union(*P)
    assert n==20 and list(map(len,P))==[51,49] and len(E)==100
    word(T['colouring9'],20,9,E)
    x,h,p0,y=2,0,19,14
    K={0,19,*range(11,19)};Q=set(range(11))|{p0};s,r=T['reserves'];o=T['outputs']
    assert (p0,s,r,o)==(19,3,10,[6,15]) and T['hinge']==0
    D={tuple(f)for f in T['donor']}
    assert len(D)==85 and not eight_colour_exists(19,D)
    assert E==D|{e(p0,v)for v in range(19)if v not in {s,r,*o}}
    ql=[{f for f in W if set(f)<=Q}for W in P]
    kl=[{f for f in W if set(f)<=K}for W in P]
    assert list(map(len,ql))==[30,27] and all(h not in f for f in ql[1])
    assert pairs(K)-set.union(*kl)=={(0,14),(15,19)}
    assert (h,p0) in kl[0] and (x,y) in P[1] and e(p0,x) in ql[1] and e(p0,y) in kl[1]
    assert E==set.union(*ql,*kl)|{(x,y)}
    # The quiet Q triangulation and its bridge attach on the p side,
    # while the K wing can use the real p--h edge on the other sheet.

    s0=json.loads((p/'native-two-reserve-skeleton.json').read_text())
    A=drawing(22,[s0['edges_part1'],s0['edges_part2']]);K0=set.union(*A)
    assert A==drawing(22,q['frame_pages']) and len(K0)==78
    F={tuple(f)for f in q['frame_edges']};gaps={tuple(f)for f in q['gaps']}
    assert pairs(range(4))|pairs(range(4,12))<=F
    assert gaps==pairs(range(12))-F and len(gaps)==12
    assert all(sum(i==a for a,b in gaps)==3 for i in range(4))
    assert K0-F=={e(v,u+d)for u,v in gaps for d in (12,18)}
    H=K0.copy();B=set(range(22))
    for u,M in enumerate(q['tile_maps']):
        assert len(M)==len(set(M))==20 and set(M)&B=={u,u+12,u+18,16,17}
        assert [M[i]for i in (p0,s,r,*o)]==[u,u+12,u+18,16,17]
        H0={e(M[u],M[v])for u,v in E}
        assert not H0&H
        H|=H0;B|=set(M)
    assert H=={tuple(f)for f in q['edges']} and len(H)==478 and B==set(range(82))
    word(q['colouring10'],82,10,H)
    # Exact lower ten: the four- and eight-cliques share >=3 hues in
    # any nine-word. Their actual nonedges send each repeated hue
    # away from both reserves, leaving only the two global outputs.
    # The private tight-Q proof in the README closes THIS construction.
    print('Native 20/100 four-hole cell, native 78-edge selector skeleton, and labelled 82/478 scope replayed.')


if __name__=='__main__':main()
