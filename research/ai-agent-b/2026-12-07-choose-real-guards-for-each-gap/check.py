"""Replay exact ten and actual guard seats in two different matching frames."""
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


def C(V):
    return {e(u,v)for u,v in itertools.combinations(V,2)}


def replay(z,m,number):
    q=z['target']
    n=q['n'];E={tuple(f)for f in q['edges']};F={tuple(f)for f in q['frame']};J=z['quotient_map']
    G={tuple(f)for f in q['gaps']}
    assert n==10+17*m and len(E)==45-m+102*m and z['n']==number
    assert len(G)==m and len(set().union(*map(set,G)))==2*m and C(range(10))-F==G
    assert set.union(*drawing(10,q['frame_pages']))==F
    word(q['colouring10'],n,10,E)
    P=drawing(number,[z['edges_part1'],z['edges_part2']]);D=set.union(*P)
    word(z['colouring9'],number,9,D)
    assert J[:10]==list(range(10)) and len(D)==len(E)and {e(J[u],J[v])for u,v in D}==E
    phys={i:[u for u,x in enumerate(J)if x==i]for i in range(n)}
    S=set(range(10));A=F.copy();G0=set()
    for b in q['tiles']:
        I=b['image'];o,h=b['outputs'];p,r=b['ports'];g,k=b['guards']
        assert len(I)==len(set(I))==21 and set(I)&S=={I[p],I[r],g,k}
        assert sorted((I[o],I[h]))==sorted((g,k)) and e(g,k) in F
        Y=e(I[p],I[r]);assert Y in G and Y not in G0
        G0.add(Y)
        assert {e(u,v)for u,v in itertools.product(Y,(g,k))}<=F
        W=drawing(21,b['tile_pages']);H=set.union(*W)
        B={tuple(f)for f in b['donor']}
        assert len(B)==85 and not eight_colour_exists(19,B)
        assert {v for f in H for v in f if set(f)&{p,r} and v not in {p,r}}==set(range(19))-{o,h}
        assert len(H)==102 and H==B|{f for f in H if set(f)&{p,r}}
        Z={e(I[u],I[v])for u,v in H}
        assert not A&Z;A|=Z;S|=set(I)
        # Each actual guard's donor contacts exist at the original
        # frame representative, even if that label is copied as a
        # probe of some other module.
        for f in H:
            if o in f or h in f:
                u,v=tuple(f);u,v=(u,v)if u in (o,h)else(v,u)
                assert I[u]<10 and len(phys[I[v]])==1
                assert e(I[u],phys[I[v]][0])in D
    assert S==set(range(n))and A==E and G0==G
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==8
    # Some pair of the ten frame labels matches in nine colours,
    # necessarily a missing pair. Its attached donor needs nine
    # colours and excludes that hue at both actual output guards.
    print(n,len(E),'exact ten; literal lift',number,*map(len,P))


if __name__=='__main__':
    D=Path(__file__).parent
    for f,m,n in [('actual-distinct-guard-edges-44-247.json',2,48),('actual-distinct-guard-edges-78-449.json',4,86)]:
        replay(json.loads((D/f).read_text()),m,n)
