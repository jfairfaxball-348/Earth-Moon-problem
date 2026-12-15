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
K=list(range(6));rim=list(range(6,11));hole=(0,1)
board=(set(combinations(K,2))-{hole})|{(a,b)for a in K for b in rim}|set(zip(rim,rim[1:]))
assert len(board)==48
def canonical(v):
    D={};return tuple(D.setdefault(c,len(D))for c in v)
profiles={p for p in product(range(3),repeat=5)if p==canonical(p) and all(a!=b for a,b in zip(p,p[1:]))}
assert len(profiles)==8
for miss,counts,exception in [(6,[30,28],(0,1,2,1,2)),(7,[28,30],(0,1,2,0,2))]:
    D=get(f'partial-{miss}.json');A,P=check(D)
    assert D['n']==12 and D['status']=='CONTROL' and D['missing']==miss
    assert len(A)==58 and list(map(len,P))==counts
    taps=set(range(11))-{miss}
    assert A==board|{(u,11)for u in taps}
    proper([0,0,1,2,3,4,5,6,5,6,5,7],A,12,8)
    seen=set()
    for distinct in (False,True):
        for p in sorted(profiles):
            g=list(range(6)) if distinct else [0,0,1,2,3,4]
            w=g+[len(set(g))+v for v in p]
            proper(w,board,11,9)
            X=set(range(9))-{w[u]for u in taps}
            assert bool(X)==(not distinct or max(p)==1 or p.count(p[miss-6])==1)
            if X:proper(w+[min(X)],A,12,9)
            if distinct and p[0]!=p[-1] and X:seen.add(p)
    assert seen=={exception}
    print(miss,'native',counts,'only both-unequal escape:',exception)
for p in profiles:
    for distinct in (False,True):
        g=[0,1,2,3,4,5] if distinct else [0,0,1,2,3,4]
        q=g+[len(set(g))+v for v in p]
        a=set(range(9))-{q[v]for v in [0,1,2,3,4,5,6,10]}
        b=a-{q[8]}
        assert bool(a and b and len(a|b)>=2)==(not distinct or p[0]==p[-1])
print('Exact abstract linked-cap relation checked across all 16 states.')
