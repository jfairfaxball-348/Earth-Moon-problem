"""Independent checks of the exact colour cover and the true, separate drawing."""
import base64
import gzip
from itertools import combinations, product
import json
from pathlib import Path
import networkx as nx


def e(u,v):
    assert u != v
    return tuple(sorted((u,v)))


def es(U):
    return {e(*f) for f in U}


def K(V):
    return es(combinations(V,2))


def G(V,U):
    h=nx.Graph()
    h.add_nodes_from(V)
    h.add_edges_from(U)
    return h


def pentagon_join(E,S,k):
    A={v for v in S if sum(v in f for f in E)==len(S)-1}
    B=S-A
    C=G(B,E&K(B))
    assert len(A)==k and len(B)==5
    assert nx.is_connected(C) and set(dict(C.degree()).values())=={2}
    assert E==K(A)|es(C.edges)|es(product(A,B))


def pages(n,U,E,w,k):
    assert not U[0]&U[1] and U[0]|U[1]==E
    for W in U:
        ok,embedding=nx.check_planarity(G(range(n),W))
        assert ok
        embedding.check_structure()
    assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v] for u,v in E)


def source(a):
    n=a['n']
    p,q=a['p'],a['q']
    V=set(range(q))-{p}
    P=list(map(es,a['pages']))
    pages(n,P,es(a['edges']),a['nine'],9)
    bank=a['source']
    x=bank['root']
    l,r=bank['bridge']
    A,B=map(set,bank['pieces'])
    assert A|B==V and A&B=={x} and l in A-{x} and r in B-{x}
    F=es(a['frame'])
    E=F&K(V)
    L=(E&K(A))|{e(x,l)}
    R=(E&K(B))|{e(x,r)}
    pentagon_join(L,A,5)
    pentagon_join(R,B,5)
    assert E==(L-{e(x,l)})|(R-{e(x,r)})|{e(l,r)}
    # The two original rank-eight bodies would each have equal
    # missing ends in seven, conflicting across the bridge.
    S={p}|V
    J=E|es(product([p],V))
    assert F&K(S)==J and len(J)==98
    return J,p,q,V


def verify(a,z):
    base,p,q,V=source(a)
    h=z['target']
    E=es(h['edges'])
    P=[es(z[f'edges_part{k}']) for k in (1,2)]
    n=h['n']
    N=z['n']
    m=len(E)
    assert m==len(P[0]|P[1])
    J=z['quotient_map']
    assert len(J)==N and set(J)==set(range(n))
    assert es((J[u],J[v]) for W in P for u,v in W)==E
    pages(N,P,P[0]|P[1],z['colouring9'],9)
    c=h['colouring10']
    assert len(c)==n and set(c)<=set(range(10)) and all(c[u]!=c[v] for u,v in E)
    F=es(h['frame'])
    assert h['p']==p and h['q']==q and set(h['bank'])==V
    assert F&K(set(range(q)))==base and e(p,q) in F
    assert e(p,q) in E and e(p,q) not in es((J[u],J[v])for u,v in P[1])
    assert not {f for f in es((J[u],J[v])for u,v in P[1])&F if q in f}
    covered={r for r in V if e(r,q) in F}
    assert covered=={1,3,8,9,15,16}
    Q=F.copy()
    occupied=set(range(q+1))
    A=[]
    for g in h['gates']:
        D=set(g['D'])
        H=set(g['H'])
        S=set(g['right'])
        assert g['p']==p and D&occupied=={p} and H<=D-{p}
        assert S<=V-covered and not (S&D)
        W=E&K(D)
        pentagon_join(W,D,6)
        Q|=W|es(product([q],D-H))|es(product(S,H))
        occupied|=D
        covered|=S
        A+=g['native']
    assert Q==E and occupied==set(range(n)) and covered==V
    assert sorted(A)==h['native_right']==[0,10]
    assert all(J.count(v)==1 for v in A+[p,q])
    # The actual p is universal on the eight-demand right bank.
    # In nine colours q differs from p and must match a right vertex.
    # A direct edge forbids that, or its rank-nine donor loses the
    # matched colour on both sides of the specified contact partition.
    assert (n,m,N)==(151,885,162)
    print(f'exact-ten {n}/{m}, native right seats {sorted(A)}; separate properly nine-coloured {N}, layers {[len(W) for W in P]}')


def main():
    f=Path(__file__).with_name('receipt.json.gz.b64')
    r=json.loads(gzip.decompress(base64.b64decode(f.read_text())))
    verify(r['source'],r['target'])


if __name__=='__main__':
    main()
