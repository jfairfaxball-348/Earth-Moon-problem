#!/usr/bin/env python3
"""Replay the actual old-edge withdrawal, exact-ten reallocations and native controls."""
from itertools import combinations
from functools import lru_cache
from pathlib import Path
from gzip import decompress
from base64 import b85decode
import json
from controls import geom,word
from rotation import edge,edges
P=Path(__file__).resolve().parent
def bits(S):
    while S:
        q=S&-S;S-=q;yield q.bit_length()-1
def atlas(d):
    src=d['source'];E=geom(src);word(src,E,9)
    n=src['n'];w=src['weight'];c=src['cap'];A=[0]*n
    assert len(w)==n and all(isinstance(x,int)and x>0 for x in w)
    assert sum(w)==9*c
    for a,b in E:A[a]|=1<<b;A[b]|=1<<a
    H=(1<<n)-1;T=[]
    def rec(S,B,z):
        assert z<=c
        if z==c:T.append(B)
        while S:
            v=S&-S;S-=v;u=v.bit_length()-1
            rec(S&~A[u],B|v,z+w[u])
    rec(H,0,0)
    assert sorted(T)==d['class_masks']
    for j,v in d['single_word'].items():
        q=list(map(int,v))
        assert len(q)==n and set(q)==set(range(9)) and all(q[u]!=q[v]for u,v in E)
        assert int(j)==sum(1<<i for i,a in enumerate(q)if a==8)
    a,b=src['removed'];assert (a,b)not in E and w[a]+w[b]==c
    assert A[a]|A[b]|(1<<a)|(1<<b)==H
    assert len(T)==701 and sorted(T).count((1<<a)|(1<<b))==1
    L=[tuple(t for t in T if t>>u&1)for u in range(n)]
    @lru_cache(None)
    def cover(S):
        if not S:return True
        v=(S&-S).bit_length()-1
        return any(not t&~S and cover(S^t)for t in L[v])
    return E,sorted(T),cover

def shape(d,S,need_closure):
    E,L,cover=S;n=d['n']-2;H=(1<<n)-1;B=(n,n+1)
    W=edges(d['edges'],d['n']);X,Y=[set(v)for v in d['contacts']]
    assert B==tuple(d['reserved_edge'])
    assert W==E|{B}|{edge(u,h)for V,h in zip((X,Y),B)for u in V}
    p=d['pre_word9'];assert len(p)==n+2 and set(p)==set(range(9))
    assert p[n]==p[n+1] and all(p[u]!=p[v]for u,v in W-{B})
    F0=[a for a in L if all(not (a>>u&1)for u in X)]
    F1=[a for a in L if all(not (a>>u&1)for u in Y)]
    q=any(not a&b and cover(H^a^b)for a in F0 for b in F1)
    assert q!=need_closure
    if not need_closure:
        assert W==geom(d)
        word(d,W,9)
        print('Native released-base facial arc',d['n'],len(W))
        return
    word(d,W,10);assert len(W)==6*d['n']-12
    A=[set()for _ in range(d['n'])]
    for a,b in W:A[a].add(b);A[b].add(a)
    assert all(len(A[a]&A[b])>=2 for a,b in W)
    def found(U,k):
        if not k:return True
        while len(U)>=k:
            v=min(U);U.remove(v)
            if found(U&A[v],k-1):return True
        return False
    assert not found(set(range(d['n'])),9)

if __name__=='__main__':
    d=json.loads(decompress(b85decode(''.join((P/'charts.b85').read_text().split()))))
    S=atlas(d['atlas'])
    print('Native weighted donor after actual withdrawal',d['atlas']['source']['n'],len(S[0]),len(S[1]))
    seen=set()
    for g in d['abstract']:
        k=frozenset(map(tuple,g['edges']));assert k not in seen;seen.add(k)
        shape(g,S,True)
    print(len(seen),'checked exact-ten retargets; no planar split assumed')
    for g in d['native']:shape(g,S,False)

    for g in d.get('alternate_native',[]):
        n=g['n'];E=geom(g);word(g,E,9)
        H=tuple(g['reserved_edge']);assert H==(n-2,n-1) and H in E
        source=edges(g['source']['edges'],n-2)
        assert {e for e in E if max(e)<n-2}==source
        assert E==source|{H}|{edge(i,h)for h,V in zip(H,g['contacts'])for i in V}
        Q=g['pre_word9'];assert len(Q)==n and set(Q)==set(range(9)) and Q[H[0]]==Q[H[1]]
        assert all(Q[a]!=Q[b]for a,b in E-{H})
        print('Alternate native held-edge aperture',n,len(E))
