#!/usr/bin/env python3
"""Independent labelled-union, colouring and weight checks; standard library only."""
from itertools import combinations
from pathlib import Path
from functools import lru_cache
import json,sys
from rotation import edge,edges,sheet
P=Path(__file__).resolve().parent

def K(U):return set(combinations(sorted(U),2))
def geom(d):
    n=d['n'];E=edges(d['edges'],n);Q=[edges(z,n)for z in d['pages']]
    assert len(Q)==len(d['rot'])==2 and not Q[0]&Q[1] and Q[0]|Q[1]==E
    for q,r in zip(Q,d['rot']):sheet(n,q,r)
    return E
def word(d,E,k):
    w=d['word'+str(k)]
    assert len(w)==d['n'] and set(w)==set(range(k))
    assert all(w[u]!=w[v]for u,v in E)
def independent(V,E):
    V=list(sorted(V));m=len(V);M={v:i for i,v in enumerate(V)};A=[0]*m
    for u,v in E:
        if u in M and v in M:
            a,b=M[u],M[v];A[a]|=1<<b;A[b]|=1<<a
    def f(S,T):
        while T:
            z=T&-T;T-=z;j=z.bit_length()-1;X=S|z
            yield X
            yield from f(X,T&~A[j])
    return tuple(f(0,(1<<m)-1)),A
def rank8(V,E):
    if len(V)==15:
        assert all(E&K(s)for s in combinations(sorted(V),3))
        return
    D,A=independent(V,E)
    m=len(V);cap=max(x.bit_count()for x in D)
    B=[sorted((x for x in D if x>>j&1),key=int.bit_count,reverse=True)for j in range(m)]
    @lru_cache(None)
    def colour(S,k):
        if not S:return True
        n=S.bit_count()
        if n>k*cap:return False
        if n<=k:return True
        v=max((i for i in range(m)if S>>i&1),key=lambda i:(S&A[i]).bit_count())
        return any(colour(S^U,k-1)for U in B[v]if S&U==U)
    assert not colour((1<<m)-1,7)
def plates(d):
    E=geom(d);word(d,E,9);n=d['n'];h=d['hub']
    F=d['faces'];assert len(F)==4 and all(len(T)==3 for T in F)and sorted(sum(F,[]))==list(range(12))
    B=edges(d['base_edges'],n);assert B<=E and all(B&K(T)for T in combinations(range(12),4))
    assert all(K(T)<=B for T in F)
    L=d.get('locals')or[d['local']]*4;seen=set(range(12))|{h}
    for T,l,M in zip(F,L,d['mounts']):
        M=dict(M);assert set(M)==set(range(l['n']))and len(set(M.values()))==l['n']
        assert M[l['hub']]==h and set(T)=={M[u]for u in l['base']}
        assert seen&set(M.values())=={h}|set(T)
        seen.update(M.values())
        V=set(M.values())-{h}
        assert all(edge(u,h)in E for u in V-set(T))
        rank8(V,E)
    assert seen==set(range(n))
    # An eight-colouring has to use the pole hue on each plate body.
    # Nonboundary sites are adjacent to the pole; alpha(B)<=3 forbids four hits.
    return E
def pullback(d,E,old):
    G=d['groups']
    n=d['n']; assert len(G)==n and all(G)
    assert sorted(sum(G,[]))==list(range(old['n']))
    M={u:i for i,S in enumerate(G)for u in S}
    assert all(M[u]!=M[v]for u,v in edges(old['edges'],old['n']))
    assert E=={edge(M[u],M[v]) for u,v in old['edges']}
    return M
def overlaps(d):
    old=d['source'];plates(old)
    E=geom(d);word(d,E,9);M=pullback(d,E,old)
    assert any(any(u<12 for u in S) and any(u>12 for u in S)for S in d['groups'])
    assert all(len({M[u]for _,u in M0})==len(M0)for M0 in old['mounts'])
    # A quotient colouring pulls back to an ordinary colouring of the source.
    print('Native exact-nine overlap',d['n'],len(E))
def weights(d,target=9):
    E=geom(d);n=d['n'];w=d['weight'];c=d['cap']
    assert len(w)==n and all(isinstance(a,int)and a>=0 for a in w) and isinstance(c,int) and c>0
    D,_=independent(range(n),E)
    W=[sum(w[u]for u in range(n)if s>>u&1)for s in D]
    assert max(W)<=c
    if target==9:
        assert sum(w)==9*c
        word(d,E,9);M=pullback(d,E,d['source'])
        w0=d['source']['weight4']
        assert [sum(w0[u]for u in S)for S in d['groups']]==w
        if 'tight_count'in d:assert W.count(c)==d['tight_count']
        print('Native exact fractional-nine quotient',n,len(E),'tight sets',W.count(c))
    else:
        assert sum(w)>9*c
        if isinstance(d.get('word10'),list):word(d,E,10)
        print('Native ten-colour witness',n,len(E),'integer weight',sum(w),'stable cap',c)
if __name__=='__main__':
    if len(sys.argv)>1:
        d=json.loads(Path(sys.argv[1]).read_text())
        if isinstance(d,dict):weights(d,10)
    else:
        d=json.loads((P/'graphs.json').read_text())
        for v in d['overlap']:overlaps(v)
        for v in d['fractional']:weights(v)
        for v in d['facial']:print('Native exact-nine facial donor',v['n'],len(plates(v)))
