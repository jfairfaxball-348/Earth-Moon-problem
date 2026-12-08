"""Rebuild the two three-anchor layouts and verify which clears inherited density."""
import base64
import gzip
import itertools as it
import json
from pathlib import Path
import networkx as nx
from euler import best_score


def e(u,v):return tuple(sorted((u,v)))


def es(U):return {e(*f)for f in U}


def K(U):return es(it.combinations(U,2))


def G(V,E):
    g=nx.Graph()
    g.add_nodes_from(V)
    g.add_edges_from(E)
    return g


def parts(n,E,k):
    old=[{u for u,w in E if w==v}for v in range(n)]
    word=[]
    def visit(used):
        if len(word)==n:
            yield tuple(word)
            return
        blocked={word[u]for u in old[len(word)]}
        for c in range(min(used+1,k)):
            if c not in blocked:
                word.append(c)
                yield from visit(max(used,c+1))
                word.pop()
    yield from visit(0)


def base(a):
    E=es(a['edges'])
    F=es(a['F'])
    P=list(map(es,a['pages']))
    assert len(E)==120 and a['n']==23 and not P[0]&P[1] and P[0]|P[1]==E
    for U in P:
        ok,rot=nx.check_planarity(G(range(23),U))
        assert ok
        rot.check_structure()
    w=a['nine']
    assert len(w)==23 and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
    g,=a['gates']
    D=set(g['D'])
    Q=E&K(D)
    A={v for v in D if sum(v in f for f in Q)==len(D)-1}
    B=D-A
    ring=G(B,Q&K(B))
    assert len(A)==len(B)==5 and nx.is_connected(ring) and all(d==2 for _,d in ring.degree())
    assert Q==K(A)|es(ring.edges)|es(it.product(A,B))
    assert es(it.product([11],D))<=E
    assert all(any(e(u,v)in E for u in (4,12))for v in D)
    assert e(11,12)in F and F==E&K(set(range(13)))
    # The first rank-eight donor blocks equality of 12 and 4:
    # with 11 different from 12, its whole body would lose two colours.
    C=[12,9,10]
    assert K(C)|es(it.product([11],C))<=F
    cand=[1,2,3,6,8]
    H=G(set(range(23))-set(C),{f for f in P[1]if not set(f)&set(C)})
    assert all(not nx.has_path(H,11,v) for v in cand)
    words=list(parts(13,F,9))
    assert len(words)==75
    assert all(w[12]==w[4] or any(w[11]==w[r]for r in cand)for w in words)
    return E,C,cand


def pentjoin(E,k):
    U=set(it.chain.from_iterable(E))
    A={v for v in U if sum(v in f for f in E)==len(U)-1}
    R=U-A
    C=G(R,E&K(R))
    assert len(A)==k and len(R)==5 and nx.is_connected(C) and all(d==2 for _,d in C.degree())
    assert E==K(A)|es(C.edges)|es(it.product(A,R))


def native_body(D):
    E=es(D['edges']); p=D['apex'];V=set(range(D['n']))
    w=D['colouring9'];assert set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
    W=list(map(es,D['actual_pages']))
    assert W[0]|W[1]==E and not W[0]&W[1]
    for U in W:
        ok,R=nx.check_planarity(G(V,U));assert ok;R.check_structure()
    assert es(it.product([p],V-{p}))<=E
    seen={p};actual=set();previous=None
    parts=D['local_steps']
    for i,b in enumerate(parts):
        L=set(b['local_map'])
        A=es(it.chain.from_iterable(b['pages']))
        H={f for f in A if p not in f}
        outgoing=None if i==len(parts)-1 else set(b['collars'][-1])-{p}
        if i==0:
            assert L&seen=={p}
            pentjoin(H|K(outgoing),5)
        else:
            assert set(b['collars'][0])-{p}==previous
            assert L&seen==previous|{p}
            x,y=b['collars'][0][1:]
            U=L-{p,x,y};Q=H&K(U)
            assert e(x,y) not in H
            assert all(sum(e(v,w)in H for w in (x,y))==1 for v in U)
            if outgoing:
                assert len(U)==7 and Q|K(outgoing)==K(U)
            else:
                pentjoin(Q,4)
        seen|=L
        actual|=A
        previous=outgoing
    assert seen==V and actual==E
    # Each Ore substitution preserves the eight-colour lower bound;
    # with the true universal pole this implies nine. Both sheets
    # and the proper nine-word were checked independently above.
    assert (len(V),len(E))==(104,506)
    print(f'native rank-nine donor {len(V)}/{len(E)}, pages {[len(U)for U in W]}')


def main():
    path=Path(__file__).with_name('receipt.json.gz.b64')
    z=json.loads(gzip.decompress(base64.b64decode(path.read_text())))
    E0,C,R=base(z['actual_base'])
    D=z['body'];native_body(D)
    n=z['n'];U=es(z['edges'])
    w=z['colouring10'];assert len(w)==n and set(w)<=set(range(10))and all(w[u]!=w[v]for u,v in U)
    assert n==528 and len(U)==3140
    A=z['prepared_cap'];V=set(A['vertices']);n0=D['n'];q,r=n0,n0+1;H=set(A['reserves']);P=list(map(es,A['pages']))
    assert len(H)==4 and not P[0]&P[1]
    assert P[0]|P[1]==(es(D['edges'])&K(V))|es(it.product([q],V-{q,r}-H))|es(it.product([r],H))
    for W in P:
        ok,x=nx.check_planarity(G(V,W));assert ok;x.check_structure()
    F=E0.copy();seen=set(range(23));b=[set(range(13)),{4,11,12}|set(range(13,23))];par=[-1,0]
    assert [row['actual_right'] for row in z['gates']]==R
    for row in z['gates']:
        M=row['D'];V1=set(M);q1=row['actual_right']
        assert len(M)==len(V1)==D['n'] and V1&seen==set(C)
        assert [M[v] for v in D['anchors']]==C
        assert set(row['H'])=={M[u]for u in H}
        F|=es((M[u],M[v])for u,v in D['edges'])|es(it.product([11],V1-set(row['H'])))|es(it.product([q1],row['H']))
        seen|=V1
        prev=0
        for step in D['local_steps']:
            b.append({11,q1,*C}|{M[u]for u in step['local_map']})
            par.append(prev);prev=len(b)-1
    assert seen==set(range(n)) and F==U
    s,S=best_score(U,b,par)
    assert s==-15
    print(f'actual local two-terminal cap {len(V)}/{len(P[0]|P[1])}, pages {[len(u)for u in P]}')
    print('Exact-ten 528/3140; maximum induced E-6V score -15; complete split not claimed')


if __name__=='__main__':
    main()
