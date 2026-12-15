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
from collections import Counter
root=Path(__file__).resolve().parent
def pairs(V):return {tuple(sorted(e))for e in combinations(V,2)}
def col(n,A,lists):
    N=[set()for _ in range(n)]
    for u,v in A:N[u].add(v);N[v].add(u)
    c=[-1]*n
    def rec(L):
        if not L:return True
        if not all(L.values()):return False
        u=min(L,key=lambda v:(L[v].bit_count(),-len(N[v]&L.keys()),-len(N[v]),v))
        h=L[u]
        while h:
            b=h&-h;h^=b;c[u]=b.bit_length()-1
            M={v:(d&~b if v in N[u]else d)for v,d in L.items()if v!=u}
            if rec(M):return True
        c[u]=-1
        return False
    return c if rec(dict(enumerate(lists)))else None
def parts(p,n):
    if len(p)==n:
        yield p;return
    for x in range(max(map(int,p),default=-1)+2):yield from parts(p+str(x),n)
def proper(w,n,A,q):
    assert len(w)==n and all(h in range(q)for h in w) and all(w[u]!=w[v]for u,v in A)
def theorem(C):
    W=set(range(1,15));L=next(Q for Q in combinations(sorted(W),7)if pairs(Q)<=C);R=sorted(W-set(L))
    F=[(u,v)for u,v in C if (u in L and v in R)or(v in L and u in R)]
    assert len(F)==1
    x,y=F[0];assert 0 not in (x,y)
    assert C==pairs(L)|pairs(R)|{(0,u)for u in W-{x,y}}|{(x,y)}
    # Each K7 uses all seven hues. In a seven-word, 0 must copy its
    # unique nonneighbor in each K7, violating x--y.
    proper(col(15,C,[255]*15),15,C,8)
    return {e:col(15,C-{e},[127]*15)for e in sorted(C)}
def check(D):
    A=set(map(tuple,D['edges']));n=D['n'];P=[set(map(tuple,p))for p in D['pages']]
    assert len(A)==len(D['edges']) and all(0<=a<b<n for a,b in A)
    assert len(P)==len(D['rot'])==2 and not P[0]&P[1] and A==P[0]|P[1]
    for p,r in zip(P,D['rot']):faces(n,p,r)
    proper(D['word9'],n,A,9)
    N=[set()for _ in range(n)]
    for u,v in A:N[u].add(v);N[v].add(u)
    def clique(S,k):
        S=set(S)
        while len(S)>=k:
            v=S.pop()
            if k==1 or clique(S&N[v],k-1):return True
        return False
    assert not clique(range(n),8)
    assert all(not clique(N[a]&N[b],7)for a,b in combinations(range(n),2)if b not in N[a])
    assert len(set(D['independent']))>=4 and not pairs(D['independent'])&A
    C={e for e in A if e[1]<15};assert len(C)==55
    groups=D['groups'];V=sum(groups,[]);assert V==list(range(15,n))
    K0=set(map(tuple,D.get('inequalities',[D.get('inequality')])))
    assert K0=={e for e in A if e[0]>=15}
    assert sorted(tuple(sorted((next(i for i,g in enumerate(groups)if u in g),next(i for i,g in enumerate(groups)if v in g))))for u,v in K0)==list(combinations(range(len(groups)),2))
    assert all(len(N[u]&set(g))==1 for u in range(15)for g in groups)
    cnt=Counter();extra=[]
    for k in parts('',len(V)):
        w=dict(zip(V,map(int,k)))
        if any(w[u]==w[v]for u,v in K0):
            cnt['comparison']+=1;continue
        M=[set(w[v]for v in N[u]if v in w)for u in range(15)]
        cap=len(set.intersection(*M))
        mono=sum(len({w[v]for v in g})==1 for g in groups)
        if cap>=2:
            cnt['cover exclusion']+=1
            if mono<2:extra.append(k)
            continue
        assert mono<2
        y=col(15,C,[511^sum(1<<d for d in m)for m in M])
        assert y is not None,(D['name'],k)
        proper(y+list(w.values()),n,A,9)
        cnt['lift']+=1
    assert sorted(extra)==D.get('additional_exclusions',[])
    if len(groups)==2:
        W=theorem(C);x=col(15,C,[255]*15)
        for e in A:
            if e in C:
                y=W[e]+[7]*len(groups[0])+[8]*len(groups[1])
            elif e in K0:
                y=x+[8]*len(V)
            else:
                u,v=e
                f=next(f for f in W if u in f)
                a=7 if v in groups[0]else 8
                y=W[f][:]+[7]*len(groups[0])+[8]*len(groups[1]);y[u]=a
            proper(y,n,A-{e},9);assert y[e[0]]==y[e[1]]
            assert all(len({y[v]for v in g})==1 for g in groups)
    print(D['name'], n,len(A), list(map(len,P)),dict(cnt), 'non-monochromatic-cover exclusions',extra)
    return A,P,C
files=['binary.json','triple-pure.json','triple-mixed.json']
G=[json.loads((root/f).read_text())for f in files]
Q=[check(D)for D in G]
assert all(Q[0][0]=={e for e in A if e[1]<19} and Q[0][1]==[{e for e in p if e[1]<19}for p in P]for A,P,C in Q[1:])
