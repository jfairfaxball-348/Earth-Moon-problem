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
d=get('graft-59.json');A,AP=check(d);n=d['n']
W=[list(map(int,s))for s in get('menu.json')]
for w in W:proper(w,A,n,9)
M={e for e in combinations(range(n),2) if e not in A}
assert len(M)==1419
assert all(any(w[u]==w[v] for w in W)for u,v in M)
def cliques(C,k):
    if k==0:yield ();return
    for a in sorted(C):
        C.remove(a)
        if len(C)<k-1:return
        for t in cliques({b for b in C if (a,b)in A},k-1):yield (a,)+t
counts=[]
for k in range(2,8):
    Q=list(cliques(set(range(n)),k))
    signatures={tuple(sum(1<<w[u]for u in t)for w in W)for t in Q}
    assert len(signatures)==len(Q)
    counts.append(len(Q))
assert counts==[292,666,863,631,240,36] and not list(cliques(set(range(n)),8))
print(len(W),'words;',len(M),'co-colourable nonedges; separated cliques',counts)
G=get('triangle1.json');H=get('degree-ten.json')
E0,P0=check(G);E1,P1=check(H)
assert (G['n'],H['n'])==(62,62) and (len(E0),len(E1))==(316,317)
assert G['status']==H['status']=='CONTROL'
assert all(p<=q<=r for p,q,r in zip(AP,P0,P1))
u,v,j=H['added']
assert P1[j]-P0[j]=={(u,v)} and P1[1-j]==P0[1-j]
assert sum(v in e for e in E1)==10
assert {(a,b)for a,b in E0 if a>=59}=={(59,60),(59,61),(60,61)}
def lists(E,w):
    proper(w,A,n,9)
    return [{c for c in range(9)if all(w[a]!=c for a,b in E if b==v and a<59)}for v in range(59,62)]
def lifts(L):return [p for p in product(*map(sorted,L))if len(set(p))==3]
L=lists(E0,G['blocked_parent'])
assert len(set(map(frozenset,L)))==1 and len(L[0])==2 and not lifts(L)
w=H['blocked_parent'];X=lists(E0,w);Y=lists(E1,w)
assert all(len(l)==2 for l in X)
assert sorted(map(len,Y))==[1,2,2] and len(set.union(*Y))==2
Y0=lifts(X);assert Y0 and not lifts(Y)
proper(w+list(Y0[0]),E0,62,9)
print('Native old triangle cut',L,'and new degree-ten cut',X,'=>',Y)
if len(sys.argv)>1:
    target=json.loads(Path(sys.argv[1]).read_text())
    F=es(target);t=target['n']
    assert len(F)==len(target['edges']) and all(0<=u<v<t for u,v in F)
    assert t>n and {e for e in F if e[1]<n}==A, 'Expected the unchanged donor on labels 0–58'
    Adj={v:set()for v in range(n,t)}
    for u,v in F:
        if v>=n:Adj[v].add(u)
        if u>=n:Adj[u].add(v)
    touched={n};todo=[n]
    for v in todo:
        for u in Adj[v]:
            if u>=n and u not in touched:touched.add(u);todo.append(u)
    passed=touched==set(Adj) and all(len(Tap)<=9 for Tap in Adj.values())
    print('Gate certificate: either K9 or nine-colourable, so no biplanar ten-colour witness.' if passed else 'Outside scope: disconnected exterior or degree above nine.')
