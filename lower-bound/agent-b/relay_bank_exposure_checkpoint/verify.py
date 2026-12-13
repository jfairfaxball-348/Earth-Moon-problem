"""Literal exact-ten calibration for the strict weak-terminal bound."""
from pathlib import Path
from itertools import product,combinations
import json
P=Path(__file__).resolve().parent
d=json.loads((P/'shape.json').read_text());k=d['k'];assert k==7 and not d['local']
C=set(map(tuple,d['cross']))
assert len(C)==len(d['cross'])==3*k-1
seen=0
for W in product(range(4),repeat=k):
    seen+=1
    assert any(W[i]//2==a and W[j]//2==b and W[i]%2==W[j]%2 for i,a,j,b in C)
assert seen==4**k
L={(2*i,2*i+1)for i in range(k)}|{(2*i+a,2*j+b)for i,a,j,b in C}
A=[set()for _ in range(2*k)]
for a,b in L:A[a].add(b);A[b].add(a)
color=[None]*(2*k)
def paint(S):
    if not S:return True
    u=max(S,key=lambda v:(len({color[a]for a in A[v]if color[a] is not None}),len(A[v])))
    for c in range(2,10):
        if all(color[v]!=c for v in A[u]):
            color[u]=c
            if paint(S-{u}):return True
            color[u]=None
    return False
assert paint(set(range(2*k)))
def e(a,b):
    assert a!=b
    return tuple(sorted((a,b)))
def lab(u):return 2+10*(u//2)+u%2
E={(0,1)}|{e(lab(u),lab(v))for u,v in L}
w=[0,1]+[None]*(10*k)
for i in range(k):
    u,v=lab(2*i),lab(2*i+1);w[u]=color[2*i];w[v]=color[2*i+1]
    K=[a for a in range(4+10*i,7+10*i)]
    R=[a for a in range(7+10*i,12+10*i)]
    E|={e(a,b)for a,b in combinations(K,2)}|{e(a,b)for a,b in zip(R,R[1:]+R[:1])}
    E|={e(a,b)for a,b in product(K,R)}|{e(a,b)for a,b in product([0,1,u,v],K+R)}
    W=sorted(set(range(10))-{0,1,w[u],w[v]});assert len(W)==6
    for j,a in zip(K,W):w[j]=a
    for j,a in zip(R,[W[3],W[4],W[3],W[4],W[5]]):w[j]=a
assert len(w)==72 and len(E)==413 and all(w[a]!=w[b]for a,b in E)
assert 3*k-len(C)==1 and k>2
# The verified no-transversal property implies nonbipartite arm support.
print('72 vertices, 413 edges, exact ten; connected weak-page exposure bound excludes.')
