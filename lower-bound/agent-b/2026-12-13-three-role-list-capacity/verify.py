#!/usr/bin/env python3
"""Replays actual three-role panels and abstract exact-ten charts without packages."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation import edge,edges,sheet
P=Path(__file__).resolve().parent

def K(A):return set(combinations(sorted(A),2))
def join(A,B):return {edge(u,v)for u,v in product(A,B)}
def load(name):return json.loads((P/name).read_text())
def geom(d):
    n=d['n'];E=edges(d['edges'],n);Q=[edges(q,n)for q in d['pages']]
    assert len(Q)==len(d['rot'])==2 and not Q[0]&Q[1] and Q[0]|Q[1]==E
    for q,r in zip(Q,d['rot']):sheet(n,q,r)
    return E,Q
def words(d,E,w,k):
    assert len(w)==d['n'] and set(w)==set(range(k)) and all(w[u]!=w[v]for u,v in E)
def components(U,N):
    V=set(U)
    while V:
        B={min(V)}
        while (C:=B|{x for y in B for x in N[y] if x in V})!=B:B=C
        yield B;V-=B
def faces(d):
    E,Q=geom(d);H=set(d['hub']);B=set(d['base']);U=set(d['private']);n=d['n']
    assert sorted(H|B|U)==list(range(n))and(len(H),len(B),len(U))==(3,2,5)
    assert E==K(H)|K(B)|K(U)|join(U,H|B);words(d,E,d['word8'],8)
    assert set(map(tuple,d['ghost']))==K(H)|K(B)
    for q,r in zip(Q,d['ghost_rot']):
        sheet(n,q|K(H)|K(B),r)
        N=[set()for _ in range(n)]
        for u,v in q:N[u].add(v);N[v].add(u)
        for C in components(B|U,N):
            assert len({u for v in C for u in N[v]}&H)<=2
    print('reusable native three-role panel',n,len(E))
def sulanke(X,E):
    F=K(X)-E;V={v for e in F for v in e}
    assert len(X)==11 and len(V)==len(F)==5
    assert all(sum(v in e for e in F)==2 for v in V)
def modeB(d,E):
    B=[set(A)for A in d['base']];U=[set(A)for A in d['arms']];H=set(d['hub'])
    assert sorted(list(H)+sum((list(A) for A in B+U),[]))==list(range(d['n']))
    assert len(B)==len(U)
    k=len(B); T=d.get('hub_pass',[list(H)]*k)
    assert K(H)<=E and len(T)==k
    for A,V,S in zip(B,U,T):
        assert len(S)==len(set(S)) and set(S)<=H and join(S,V)<=E
        h=len(S)
        if h==1:sulanke(A|V,E)
        else:assert h in (2,3) and len(A|V)==10-h and K(A|V)<=E
    return H,B,T
def abstract(d):
    E=edges(d['edges'],d['n']);H,B,T=modeB(d,E);G=d['groups'];k=len(B)
    assert sorted(sum(G,[]))==sorted(set.union(*B)) and all(K(A)<=E for A in G)
    assert len(H)*len(G)<k
    words(d,E,d['word10'],10)
    if (a:=d.get('link')):
        Z=set(a['clique']);r=a['root'];assert r not in Z and len(Z)==8 and K(Z)<=E
        assert {v for v in Z if edge(v,r)not in E}=={u for u,Q in a['folds']}
        for u,Q in a['folds']:
            assert len(set(Q))==8 and not set(Q)&(Z|{r}) and K(Q)<=E
            assert all(edge(v,r)in E or edge(v,u)in E for v in Q)
    print('exact-ten target',d['n'],len(E),'literal nonbiplanarity checked' if a else 'no full split certified')
def native(d,chrom):
    E,_=geom(d)
    H,B,T=modeB(d,E)
    assert len(H)==3 and all(set(S)==H for S in T)
    words(d,E,d['word'+str(chrom)],chrom)
    if chrom==8:assert K(H|set(d['arms'][0]))<=E
    else:
        A=set(d['literal_clique']);assert len(A)==4 and A<=set.union(*B) and K(A)<=E
        # With only eight colours each private K5 uses all nonhub hues,
        # then every base site uses one of the three hub hues, contradicting A.
    print('native exact',chrom,d['n'],len(E))
def a_rim(d):
    E,_=geom(d);h=d['hub'];Y=set(d['body']);B=set(d['base'])
    sulanke(Y,E); assert sorted(Y|{h})==list(range(d['n'])) and len(B)==3
    assert {v for v in Y if edge(v,h)not in E}==B
    words(d,E,d['word9'],9)
    print('native rank-nine three-site mandatory donor',d['n'],len(E))

if __name__=='__main__':
    for d in load('panels.json'):faces(d)
    for d in load('exact-targets.json'):abstract(d)
    for d in load('native-eight.json'):native(d,8)
    a_rim(load('native-A-three-site.json'))
    f=P/'native-nine.json'
    if f.exists():
        for d in load(f.name):native(d,9)
    g=P/'native-mixed.json'
    if g.exists():
        for d in load(g.name):
            E,_=geom(d)
            modeB(d,E)
            assert any(len(S)==1 for S in d['hub_pass'])
            words(d,E,d['word9'],9)
            print('native mixed exact nine',d['n'],len(E))
