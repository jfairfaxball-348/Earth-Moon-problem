"""Replay the two forced triple donor, 8-hue aperture, and trimmed nine-critical core."""
import itertools as I
from collections import Counter
import json
from pathlib import Path

J=json.loads(Path(__file__).with_name('certificate.json').read_text())
def edge(u,v):return tuple(sorted((u,v)))
def clique(V):return {edge(u,v)for u,v in I.combinations(V,2)}
def pages(q):
    P=[set(map(tuple,p))for p in q['pages']]
    assert not P[0]&P[1]
    assert all(a<b for p in P for a,b in p)
    return P
def valid(w,E,k):
    return all(0<=w[u]<k and 0<=w[v]<k and w[u]!=w[v]for u,v in E)
def sphere(R,E):
    T={(u,v)for u,row in enumerate(R)for v in row}
    assert len(T)==sum(map(len,R)) and all(u!=v and (v,u)in T for u,v in T)
    assert {edge(u,v)for u,v in T}==E
    U=set(range(len(R)))
    while U:
        u=min(U);S={u};W=[u]
        for u in W:
            for v in R[u]:
                if v not in S:S.add(v);W.append(v)
        U-=S
        D0={(u,v)for u,v in T if u in S}
        m=len(D0)//2;f=int(not D0)
        while D0:
            t=a,b=min(D0)
            while (a,b)in D0:
                D0.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
            assert (a,b)==t;f+=1
        assert len(S)-m+f==2

O=J['original'];P=pages(O);E=P[0]|P[1];V=set(range(O['n']))
assert O['n']==18 and list(map(len,P))==[45,44]
for p,r in zip(P,O['rot']):sphere(r,p)
is_ind=lambda T:not clique(T)&E
assert not any(is_ind(T)for T in I.combinations(V,4))
T=[t for t in I.combinations(V,3)if is_ind(t)]
D=[(a,b)for a,b in I.combinations(T,2)if not set(a)&set(b)]
assert T==[(0,8,15),(0,9,14),(2,9,14)] and D==[((0,8,15),(2,9,14))]
A,B=D[0];L=V-set(A+B)
# Colouring 18 sites with at most 8 classes of size <=3 needs two
# triples; only the two listed triples are disjoint. There are six pairs left.
def match(U):
    if not U:yield ();return
    a=min(U)
    for b in sorted(U-{a}):
        if edge(a,b) not in E:
            for t in match(U-{a,b}):yield ((a,b),*t)
MM=list(match(L));assert len(MM)==192
F={q for M in MM for q in M};assert len(F)==31
for M in MM:
    blocks=[A,B,*M];w={u:j for j,b in enumerate(blocks)for u in b};assert valid(w,E,8)
print('18/89: exactly 192 eight-colour partitions; two common literal triple classes')
S0={1,3,6,10,11,17};S1=L-S0
assert len(S0)==len(S1)==6 and all(len(set(p)&S0)==1 for p in F)
known={min(L)}
while True:
    Y=known|{v for u,v in F|{(b,a)for a,b in F}if u in known}
    if Y==known:break
    known=Y
assert known==L
covers={tuple(sorted(q|{a,b}))for q,a,b in I.product((S0,S1),A,B)}
assert len(covers)==18
# Every 8-hue cover of size 8 uses one in each triple and exactly
# one of every pair occurring in a perfect matching. The connected
# bipartite pair-support graph has precisely two such residual choices.
C=J['apex'];Q=pages(C);U=Q[0]|Q[1];n=C['n'];assert n==19 and list(map(len,Q))==[50,47]
assert {f for f in U if max(f)<18}==E and tuple(map(tuple,C['words'][0])) in MM
for p,r in zip(Q,C['rot']):sphere(r,p)
N={a for a,b in U if b==18};assert tuple(sorted(N)) in covers
assert tuple(sorted(N))==(0,1,3,6,9,10,11,17)
assert not clique(N)<=E
assert valid(C['word'],U,9)
print('19/97: actual degree-eight apex sees all eight colours; exact nine')

R=J['controls'];COV=list(map(tuple,R['covers']));assert set(COV)==covers and len(COV)==18
W={tuple(map(int,k.split(','))):w for k,w in R['words'].items()}
for a,b in I.combinations_with_replacement(range(18),2):
    FF=E|{(v,18)for v in COV[a]}|{(v,19)for v in COV[b]}|{(18,19)}
    if (a,b)in W:assert len(W[a,b])==20 and valid(W[a,b],FF,9)
    else:assert a==b and clique(COV[a])<=E
assert len(W)==168
print('All 171 two-apex 8-neighbourhood pairs: 168 proper nine words and three literal K10s')

import functools
K=J['trim'];Q=pages(K);U=Q[0]|Q[1];VV=range(K['n']);assert list(map(len,Q))==[46,39] and K['n']==18
assert {edge(K['source_vertices'][a],K['source_vertices'][b])for a,b in U}<=set.union(*pages(C))
for p,r in zip(Q,K['rot']):sphere(r,p)
assert valid(K['word'],U,9) and len(K['word'])==18
def at_most(F,k):
    G=[0 for _ in VV]
    for a,b in I.combinations(VV,2):
        if (a,b)not in F:G[a]|=1<<b;G[b]|=1<<a
    @functools.lru_cache(None)
    def independent(U):
        if not U:return ()
        v=U&-U;i=v.bit_length()-1;W=U^v
        return (v,)+tuple(v|x for x in independent(G[i]&W))+independent(W)
    full=(1<<len(VV))-1;B=independent(full)
    A=max(map(int.bit_count,B))
    C=[sorted((t for t in B if t>>i&1),key=int.bit_count,reverse=True)for i in VV]
    @functools.lru_cache(None)
    def colour(U,k):
        if not U or U.bit_count()<=k:return True
        if U.bit_count()>A*k:return False
        i=min((i for i in VV if U>>i&1),key=lambda i:(G[i]&U).bit_count())
        return any(colour(U^q,k-1)for q in C[i]if q&U==q)
    return colour(full,k)
assert not at_most(U,8)
assert all(at_most(U-{e},8)for e in U)
assert set(sum((list(e)for e in U),[]))==set(VV)
print('18/85: both planar rotations, proper nine-word, no eight-word, and all 85 edge ablations are eight-colourable')
