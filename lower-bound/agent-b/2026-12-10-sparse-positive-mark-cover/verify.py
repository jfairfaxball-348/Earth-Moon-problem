"""Replay native mark coverage, donor critical witnesses and every exact mark mask."""
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from rotation import rotation

D=json.loads(Path(__file__).with_name('certificate.json').read_bytes())
n=D['n']-1
V=set(range(n))
P=[set(map(tuple,q))for q in D['pages']]
assert len(P)==2 and not P[0]&P[1]
for q,r in zip(P,D['rot'],strict=True):
    assert len(r)==n+1
    rotation(r,q)
F=set(map(tuple,D['body_edges']))
assert len(F)==85 and n==18
S=set(D['omissions'])
assert P[0]|P[1]==F|{(u,n)for u in V-S}
a=[0]*n
for u,v in combinations(sorted(V),2):
    if (u,v)not in F:a[u]|=1<<v;a[v]|=1<<u
def indep(A):
    if not A:return []
    v=A&-A; i=v.bit_length()-1;R=A^v
    return [v]+[v|x for x in indep(a[i]&R)]+indep(R)
B=indep((1<<n)-1)
kmax=max(map(int.bit_count,B))
C=[sorted((M for M in B if M>>i&1),key=int.bit_count,reverse=True)for i in V]
@lru_cache(None)
def colour(U,k):
    if not U:return ()
    if k<=0 or U.bit_count()>kmax*k:return None
    i=min((i for i in V if U>>i&1),key=lambda i:(a[i]&U).bit_count())
    for s in C[i]:
        if s&U!=s:continue
        R=colour(U^s,k-1)
        if R is not None:return (s,*R)
    return None
allv=(1<<n)-1
assert colour(allv,8)is None
assert all(colour(allv^(1<<v),8)is not None for v in V)
profiles=[]
for mask in B:
    if any(mask>>j&1 for j in V-S):continue
    w=[-1]*(n+1);w[n]=8
    for j,s in enumerate(colour(allv^mask,8)):
        for i in V:
            if s>>i&1:w[i]=j
    for u in V:
        if mask>>u&1:w[u]=8
    assert all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in P[0]|P[1])
    profiles.append(tuple(i for i in sorted(S)if mask>>i&1))
assert n==18 and list(map(len,P))==[50,48] and S=={3,5,8,16,17}
assert len(profiles)==8 and sorted(profiles)==[(3,),(3,5),(5,),(5,16),(5,17),(8,),(16,),(17,)]
print('19/98 native five-output positive mark; exact nonempty mark classes',sorted(profiles))
