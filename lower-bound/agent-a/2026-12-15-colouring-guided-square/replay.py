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
import base64,gzip
A,AP=check(get('graft-59.json'));B,BP=check(get('dual-square.json'));d=get('guided-final.json');D,DP=check(d)
assert A=={e for e in D if e[1]<59}
assert {e for e in B if e[0]>=59}=={e for e in D if e[0]>=59}
assert d['n']==63 and d['status']=='CONTROL' and len(D)==331
W=[list(map(int,s)) for s in json.loads(gzip.decompress(base64.b64decode((root/'panel.b64').read_text().strip())))]
assert len(W)==len(set(map(tuple,W)))==1212
for w in W:proper(w,A,59,9)
def rejects(E,w):
    L=[set(range(9))-{w[u]for u,v in E if v==a and u<59}for a in range(59,63)]
    T=[(a-59,b-59)for a,b in E if a>=59]
    return not any(all(x[a]!=x[b]for a,b in T)for x in product(*L))
R=[]
for st in [{},*d['stages']]:
    if st:
        if st.get('move') is not None:
            u,v,j=st['move'];e=(u,v)
            assert e in BP[j] and u<59<=v
            BP[j].remove(e);BP[1-j].add(e)
        a,b=st['edge'];e=(a,b);j=st['page']
        assert a<59<=b and e not in B
        BP[j].add(e); B.add(e)
        proper(st['word9'],B,63,9)
    R.append(sum(rejects(B,w)for w in W))
    print(len(B),R[-1],'out of',len(W))
assert B==D and BP==DP
assert R==[2,12,39,44,46,59]
