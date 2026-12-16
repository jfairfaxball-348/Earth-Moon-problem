"""Recompute planar rotations, nine-colouring, and literal comparison cuts."""
from itertools import product
from pathlib import Path
import json,sys

def faces(n,P,R):
    assert len(R)==n and all(len(row)==len(set(row)) for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    todo=set(range(n))
    while todo:
        q=[min(todo)];todo.remove(q[0])
        for u in q:
            for v in R[u]:
                if v in todo:todo.remove(v);q.append(v)
        if len(q)==1:continue
        F={(u,v) for u in q for v in R[u]};m=len(F)//2;k=0
        while F:
            x,y=start=min(F);k+=1
            while (x,y) in F:
                F.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
            assert (x,y)==start
        assert len(q)-m+k==2

from itertools import combinations
root=Path(__file__).resolve().parent
def get(f):return json.loads((root/f).read_text())
def e(a,b):return tuple(sorted((a,b)))
def es(d):return set(map(tuple,d['edges']))
def check(d):
    n=d['n'];A=es(d);P=[set(map(tuple,p))for p in d['pages']]
    assert len(A)==len(d['edges']) and len(P)==len(d['rot'])==2 and not P[0]&P[1] and A==P[0]|P[1]
    assert all(0<=a<b<n for a,b in A)
    for p,r in zip(P,d['rot']):faces(n,p,r)
    proper(d['word9'],A,n,9)
    return A,P
def proper(w,A,n,k):
    assert len(w)==n and all(c in range(k)for c in w) and all(w[a]!=w[b]for a,b in A)
D=get('rim-hajos-critical.json');E,P=check(D)
assert D['n']==19 and D['status']=='CONTROL' and len(E)==96 and list(map(len,P))==[49,47]
def e(a,b):return tuple(sorted((a,b)))
K=list(range(6));C=list(range(6,11));F=set(combinations(K,2))|{e(a,b)for a in K for b in C}|{e(u,v)for u,v in zip(C,C[1:]+C[:1])}
X,Y=D['maps'];B=[list(map(tuple,D['deleted']))[i]for i in range(2)]
assert B==[(6,7),(6,7)] and X[6]==Y[6]
S=set(X)&set(Y)
assert S==set(D['seam'])=={X[6],1,4} and all(M[1]==1 and M[4]==4 for M in [X,Y])
assert len(set(X))==len(set(Y))==11 and set(X)|set(Y)==set(range(19))
Z=[{e(M[a],M[b])for a,b in F-{cut}} for M,cut in zip((X,Y),B)]
bridge=e(X[7],Y[7]);assert tuple(D['bridge'])==bridge and E==Z[0]|Z[1]|{bridge}
assert bridge in P[D['bridge_page']]
for u in [1,4]:assert all(e(u,v)in E for v in range(19)if v!=u)
# Shared K2 costs two colours. Each private K4 leaves three rim hues.
# A hypothetical 8-word leaves only two rim hues on each P5.
# Both path endpoints would then equal the common hinge, contradicting the bridge.
W=D['edge_deleted_word8']
assert len(W)==96 and {tuple(map(int,k.split(',')))for k in W}==E
for k,w in W.items():proper(w,E-{tuple(map(int,k.split(',')))},19,8)
def canonical(seq):
    M={};return tuple(M.setdefault(c,len(M))for c in seq)
profiles={p for p in product(range(3),repeat=5)if p==canonical(p) and all(a!=b for a,b in zip(p,p[1:]))}
assert len(profiles)==8
R={}
for a,b in product(sorted(profiles),repeat=2):
    if a[-1]==b[-1]==0:
        R[a,b]=False;continue
    w=[None]*19;w[1]=7;w[4]=8;w[X[6]]=0
    for M,V,ren in [(X,a,[0,1,2]),(Y,b,[0,3,4])]:
        hues=[ren[k]for k in V]
        for u,c in zip([6,10,9,8,7],hues):w[M[u]]=c
        free=sorted(set(range(7))-set(hues))
        for u,c in zip([0,2,3,5],free):w[M[u]]=c
    proper(w,E,19,9)
    R[a,b]=True
print('19/96 exact-nine and edge-critical, all',len(R),'rim profile pairs:',sum(R.values()),'lift,',sum(not v for v in R.values()),'blocked.')
