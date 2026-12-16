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
d=get('graft-59.json')
a,b=get('coupled.json'),get('double.json')
old,P=check(d)
for G,H,n in [(a,d,61),(b,a,63)]:
    A,Q=check(G);J,S=check(H);r=n-2
    rows=G['taps']
    assert G['status']=='CONTROL' and G['n']==n
    assert len(rows)==2 and all(len(set(row))==len(row)==8 and max(row)<59 for row in rows)
    assert all(p<=q for p,q in zip(S,Q)) and G['transfer']==[]
    assert A-J=={(v,r+i) for i,row in enumerate(rows) for v in row}|{(r,r+1)}
    assert (r,r+1) in Q[G['bridge_page']]
    assert len(A)==292+17*((n-59)//2)
    proper(G['blocked_parent'],J,H['n'],9)
    assert all(any(e(u,v) not in A for u,v in combinations(sub,2)) for row in rows for sub in combinations(row,7))
    assert len(set(rows[0])&set(rows[1]))<6
    print(n,len(A),list(map(len,Q)),'slack',6*n-12-len(A))
def pairs(w,G):
    return [set(range(9))-{w[v] for v in row} for row in G['taps']]
def rejected(w,G):
    L,R=pairs(w,G)
    assert L and R
    return len(L|R)==1
seen=set()
for w in [b['word9'][:59],a['blocked_parent'],b['blocked_parent'][:59],get('both-blocked.json')]:
    proper(w,old,59,9)
    mask=tuple(rejected(w,G) for G in (a,b))
    seen.add(mask);print(mask,[list(map(sorted,pairs(w,G))) for G in (a,b)])
assert len(seen)==4
def subdivision(F):
    R={}
    for a,b in F:R.setdefault(a,set()).add(b);R.setdefault(b,set()).add(a)
    while (v:=next((u for u,x in R.items() if len(x)==2),None)) is not None:
        p,q=R.pop(v)
        assert q not in R[p]
        R[p].remove(v);R[q].remove(v)
        R[p].add(q);R[q].add(p)
    if len(R)==5 and all(len(x)==4 for x in R.values()):return
    assert len(R)==6
    L=next(iter(R.values()));M=set(R)-L
    assert len(L)==len(M)==3 and all(R[u]==M for u in L) and all(R[v]==L for v in M)
old,Q=check(b)
seen=set()
for Z in get('cross-cuts.json'):
    j=Z['page'];edge=tuple(Z['edge']);F=set(map(tuple,Z['witness']))
    assert edge in F and edge not in old and F<=Q[j]|{edge}
    subdivision(F);seen.add((j,edge))
assert seen==set(product(range(2),product((59,60),(61,62))))
print('Verified eight inherited-page cross-comparison obstructions')
