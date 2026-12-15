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
B=json.loads(Path(sys.argv[1]).read_text());B0,BP=check(B)
d=get('remounted-rank-nine.json');A,P=check(d)
assert B['n']==42 and len(B0)==226
assert d['n']==43 and len(A)==226 and d['status']=='CONTROL'
assert list(map(len,P))==[112,114]
K=[37,38,39,40,41,42];Q=[0,2,15,20,5]
def edge(a,b):return tuple(sorted((a,b)))
rim={edge(a,b)for a,b in zip(Q,Q[1:]+Q[:1])}
J=set(combinations(K,2))|{edge(a,b)for a in K for b in Q}|rim
assert len(J)==50 and {e for e in A if set(e)<=set(K+Q)}==J
assert A-B0=={(a,42)for a in K[:-1]+Q}
assert B0-A==set(map(tuple,d['dropped'])) and len(B0-A)==10
assert len(P[0]&BP[1])+len(P[1]&BP[0])==52
assert set(map(int,d['rim_words']))==set(Q)
for u,w in d['rim_words'].items():
    proper(w,A,43,9)
    p=[w[v]for v in Q]
    assert sorted(p.count(c)for c in set(p))==[1,2,2]
    assert p.count(w[int(u)])==1
print('Exact-nine Sulanke core and all five rim modes: 43/226 [112+114].')
def kuratowski(Z):
    C={}
    for u,v in Z:
        C.setdefault(u,set()).add(v);C.setdefault(v,set()).add(u)
    while (v:=next((u for u,x in C.items() if len(x)==2),None)) is not None:
        p,q=C.pop(v)
        assert p!=q and q not in C[p]
        C[p].remove(v);C[q].remove(v);C[p].add(q);C[q].add(p)
    if len(C)==5 and all(len(x)==4 for x in C.values()):return
    X=next(iter(C.values()));Y=set(C)-X
    assert len(X)==len(Y)==3 and all(C[u]==Y for u in X) and all(C[v]==X for v in Y)
V=sorted(set(K[:-1]+Q));S=[{e for e in p if set(e)<=set(V)}for p in BP]
alive=set(range(1024))
for j,z,C in get('fixed-core-cuts.json'):
    F=set(map(tuple,C));assert j in (0,1)
    T={(v,42)for i,v in enumerate(V)if z>>i&1}
    assert (F-S[j])<=T
    kuratowski(F)
    alive={r for r in alive if ((r if j==0 else 1023^r)&z)!=z}
assert not alive
print('Nine explicit subdivisions exclude all 1,024 allocations over fixed parent core pages.')
