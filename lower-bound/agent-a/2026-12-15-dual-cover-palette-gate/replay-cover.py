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
def get(name):
    return json.loads((root/name).read_text())
def norm(a,b):return tuple(sorted((a,b)))
def es(D):return set(map(tuple,D['edges']))
def proper(w,A,k,n):
    assert len(w)==n and all(c in range(k)for c in w) and all(w[a]!=w[b]for a,b in A)

D=get('mixed-cover.json');H=get('eight-core.json');A=es(D);B=es(H)
n=D['n'];h=H['n'];assert (n,h,len(A),len(B))==(22,17,102,67)
P=[set(map(tuple,p))for p in D['pages']]
assert len(A)==len(D['edges']) and all(0<=u<v<n for u,v in A)
assert len(P)==len(D['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==A
assert list(map(len,P))==[52,50]
for p,r in zip(P,D['rot']):faces(n,p,r)
old={v:i for i,v in enumerate(D['old_labels'])}
mp=[old[v]for v in H['old_labels']]
I=set(mp);S,T=map(set,D['groups']);g=tuple(D['inequality'])
assert len(I)==17 and list(map(len,(S,T)))==[2,3]
assert not I&S and not I&T and not S&T and I|S|T==set(range(n))
assert g[0] in S and g[1] in T
J={norm(mp[u],mp[v])for u,v in B}
assert {e for e in A if set(e)<=I}==J
N=[set()for _ in range(n)]
for u,v in A:N[u].add(v);N[v].add(u)
for u in I:assert len(N[u]&S)==len(N[u]&T)==1
assert A==J|{g}|{norm(u,v)for u in I for v in N[u]&(S|T)}
assert all(v in I for v in [0,1])
assert all(v not in N[u]for u,v in combinations([0,1,4,20,21],2))

def clique(Q,k):
    Q=set(Q)
    while len(Q)>=k:
        u=Q.pop()
        if k==1 or clique(Q&N[u],k-1):return True
    return False
assert not clique(range(n),8)
assert all(not clique(N[u]&N[v],7) for u,v in combinations(range(n),2) if v not in N[u])

proper(D['word9'],A,9,n); assert set(D['words'])=={'00','01','10'}
for label,w in D['words'].items():
    proper(w,A,9,n)
    assert ''.join(str(int(len({w[u]for u in Q})==1))for Q in (S,T))==label
proper(H['word8'],B,8,h)
K=H['clique'];assert len(set(K))==7 and set(combinations(sorted(K),2))<=B
L0={u:{v if u==a else a for a,v in B if u in (a,v)}for u in range(h)}
L={u:127^sum(1<<j for j,v in enumerate(K)if v in L0[u])for u in set(range(h))-set(K)}
nodes=0
def exists(L):
    global nodes
    nodes+=1
    if not L:return True
    u=min(L,key=lambda v:(L[v].bit_count(),-len(L0[v]),v))
    m=L[u]
    while m:
        b=m&-m;m^=b
        Z={v:(z&~b if v in L0[u]else z)for v,z in L.items()if v!=u}
        if all(Z.values()) and exists(Z):return True
    return False
assert not exists(L)

def lift(w,s,t):
    x=[None]*n
    for u,v in enumerate(mp):x[v]=w[u]
    for u in S:x[u]=s
    for u in T:x[u]=t
    return x
def deletion(e,x):
    proper(x,A-{e},9,n)
    assert x[e[0]]==x[e[1]]
    assert all(len({x[u]for u in Q})==1 for Q in (S,T))
W={tuple(e):w for e,w in H['deletion_words']}
assert set(W)==B
for e,w in W.items():
    proper(w,B-{e},7,h)
    deletion(norm(*(mp[u]for u in e)),lift(w,7,8))
# A vertex-deletion seven-word follows from removing any incident edge,
# then discarding this endpoint.
for i,u in enumerate(mp):
    w=next(w for f,w in W.items()if i in f)
    for group,col in [(S,7),(T,8)]:
        x=lift(w,7,8);x[u]=col
        deletion(norm(u,next(iter(N[u]&group))),x)
deletion(g,lift(H['word8'],8,8))
print(f'{n}/{len(A)}, pages {list(map(len,P))}; core not seven-colourable ({nodes} nodes).')
print('Exact boundary bits 00,01,10; all 102 individual edge deletions restore bit 11.')
boundary=D['groups'][0]+D['groups'][1]
def partitions(p=''):
    if len(p)==5:
        yield p
    else:
        for c in range(max(map(int,p),default=-1)+2):
            yield from partitions(p+str(c))
exact=get('boundary-words.json')
assert set(exact)=={p for p in partitions() if p[0]!=p[2]}-{'00111'}
for k,w in exact.items():
    proper(w,A,9,n)
    assert k==''.join(str(w[v])for v in boundary)
print('All 36 allowed full labelled boundary partitions lift, with no SAT dependency.')
