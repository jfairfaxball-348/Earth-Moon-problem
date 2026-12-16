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
def label_tree(L,T):
    # Returns unique labelled edges or None if a proper list-colouring exists.
    L={u:set(s) for u,s in L.items()}
    adj={u:set() for u in L}
    for u,v in T:adj[u].add(v);adj[v].add(u)
    assert all(len(L[u])>=len(adj[u]) for u in L)
    out={}
    while len(adj)>1:
        u=min(u for u in adj if len(adj[u])==1)
        if len(L[u])!=1:return None
        v,=adj.pop(u); c,=L.pop(u)
        if c not in L[v]:return None
        adj[v].remove(u);L[v].remove(c);out[e(u,v)]=c
    return out if not next(iter(L.values())) else None

def lists(w,rows):
    return {u:set(range(9))-{w[v]for v in row}for u,row in rows.items()}

def cuts(d,T,rows,L,F,w_override=None):
    w=d['blocked_parent'] if w_override is None else w_override
    labels=label_tree(L,T)
    assert labels is not None
    for u in L:
        h=[c for uv,c in labels.items() if u in uv]
        assert len(set(h))==len(h) and set(h)==L[u]
    for edge in T:
        E=T-{edge}
        x=dict.fromkeys(edge,labels[edge]);q=list(edge)
        for u in q:
            for a,b in E:
                v=b if u==a else a if u==b else -1
                if v==-1 or v in x:continue
                q.append(v);x[v]=labels[e(u,v)]
        assert set(x)==set(L) and all(x[u] in L[u] for u in x)
        proper(w+[x[u] for u in range(59,d['n'])],F-{edge},d['n'],9)
    return labels

d=get('graft-59.json');F,DP=check(d)
m=get('same-drawing-modes.json')
for name,T in (
 ('translate',{(59,60),(60,61),(61,62)}),
 ('claw',{(59,60),(59,61),(59,62)}),
):
    d=get(name+'.json');A,P=check(d);assert d['status']=='CONTROL'
    assert len(A)==325 and all(q<=p for q,p in zip(DP,P))
    assert {(a,b)for a,b in A if b<59}==F
    assert {(a,b)for a,b in A if a>=59}==T
    rows={u:sorted(v for v in range(59)if (v,u)in A) for u in range(59,63)}
    assert list(rows.values())==d['taps']
    for u in rows:
        assert len(rows[u])+sum(u in e for e in T)==9
        N={a if b==u else b for a,b in A if u in (a,b)}
        assert all(any(e(a,b) not in A for a,b in combinations(C,2)) for C in combinations(N,7))
    modes={'construction':d['blocked_parent']}|m.get(name,{})
    for mode,w in modes.items():
        proper(w,F,59,9);L=lists(w,rows);label=cuts(d,T,rows,L,A,w)
        if mode=='equal_ends':assert L[59]==L[62]
        if mode=='distinct_ends':assert L[59]!=L[62]
        print(name,list(map(len,P)),mode,label)
