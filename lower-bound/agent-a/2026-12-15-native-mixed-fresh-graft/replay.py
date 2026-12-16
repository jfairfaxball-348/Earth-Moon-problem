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
L=json.loads(Path(sys.argv[1]).read_text());D=json.loads(Path(sys.argv[2]).read_text())
l,LP=check(L);r,RP=check(D);G=get('graft-fast.json');A,P=check(G)
assert (L['n'],D['n'],G['n'],len(A))==(19,21,37,191)
assert list(map(len,P))==[96,95]
M=dict(G['map']);U=G['left_seam'];V=G['right_seam']
assert set(M)==set(range(21)) and len(set(M.values()))==21
assert set(range(19))&set(M.values())==set(U)=={M[v]for v in V}
assert list(map(M.get,V))==U
a,b=tuple(G['left_drop']),tuple(G['right_drop'])
assert a in l and b in r and all(tuple(sorted((u,v)))in A for u,v in combinations(U,2))
assert set(a)&set(U)=={U[0]} and set(b)&set(V)=={V[0]}
g=next(u for u in a if u!=U[0]);h=next(u for u in b if u!=V[0])
def e(a,b):return tuple(sorted((a,b)))
bridge=e(g,M[h]);assert bridge==tuple(G['bridge'])
left=l-{a};right=r-{b}
assert left|{e(M[u],M[v])for u,v in right}|{bridge}==A
i,j=G['page_order']
for k in (0,1):
    P0=(LP[i^k]-{a})|{e(M[u],M[v])for u,v in RP[j^k]-{b}}
    if k==0:P0.add(bridge)
    assert P[k]<=P0 and P0-P[k]<=P[1-k]
proper(G['left_deleted8'],left,19,8);proper(G['right_deleted8'],right,21,8)
# With eight hues, each original omitted edge must be monochromatic to avoid
# giving an eight-word of its exact-nine source. This contradicts the bridge.
W=get('transport.json')
def normalized(w,T,v,target):
    z=dict(zip([w[u]for u in T],range(3)))
    if target==0:assert w[v]==w[T[0]]
    else:assert w[v]not in z;z[w[v]]=target
    for a in sorted(set(w)-set(z)):z[a]=next(x for x in range(9)if x not in z.values())
    return [z[a]for a in w]
for u in U[1:]:assert e(u,g)in A and e(u,M[h])in A
WL={};WR={}
for label,F,T,v,n,table in [('left',left,U,g,19,WL),('right',right,V,h,21,WR)]:
    for flag in ('0','3'):
        w=W[label]['9'][flag];proper(w,F,n,9);table[flag]=w
for a,b in [('0','3'),('3','0'),('3','3')]:
    x=normalized(WL[a],U,g,int(a))
    y=normalized(WR[b],V,h,0 if b=='0' else 4)
    t=dict(enumerate(x))
    for u,k in M.items():
        if k in t:assert t[k]==y[u]
        t[k]=y[u]
    proper([t[u]for u in range(37)],A,37,9)
    print('joint modes',(a,b),'lift')
print('Native 37/191 [96+95], exact nine; at least one bridge end is outside the seam palette.')
F=get('fresh-consumer.json');E,EP=check(F)
assert F['n']==38 and len(E)==196 and list(map(len,EP))==[99,97]
assert all(p<=q for p,q in zip(P,EP)) and F['transfers']==[]
assert set(F['taps'])==set(U)|set(bridge)
assert E-A=={(v,37)for v in F['taps']}
# Panel is exactly K2 joined to (K2 plus isolated hinge).
T=set(F['taps']);C=set(U[1:]);O=set(U[:1])|set(bridge)
assert {f for f in E if set(f)<=T}=={e(*C),bridge}|{e(a,b)for a in C for b in O}
print('Native 38/196 [99+97] consumes the full seam palette and at least one fresh hue.')
