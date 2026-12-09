from collections import defaultdict
from itertools import combinations
from pathlib import Path
import json

p=Path(__file__).resolve().parents[3]/'validation'/'degree11_witness.json'
d=json.loads(p.read_text())
n=d['num_vertices']
P=[set(map(tuple,d[f'edges_part{i}']))for i in (1,2)]
assert not P[0]&P[1]
for E,R in zip(P,d['rotations'],strict=True):
    assert len(R)==n
    if isinstance(R,dict):R=[R[str(i)]for i in range(n)]
    V={(i,j)for i,L in enumerate(R)for j in L}
    assert sum(map(len,R))==len(V) and all((j,i)in V for i,j in V)
    assert {tuple(sorted((i,j)))for i,j in V}==E and all(0<=a<b<n for a,b in E)
    remaining=set(range(n))
    while remaining:
        Q=[remaining.pop()]
        for u in Q:
            for w in R[u]:
                if w in remaining:remaining.remove(w);Q.append(w)
        W={(u,w)for u in Q for w in R[u]}
        m=len(W)//2
        f=int(not W)
        while W:
            u,w=z=min(W)
            while True:
                W.remove((u,w))
                L=R[w];u,w=w,L[(L.index(u)+1)%len(L)]
                if (u,w)==z:break
            f+=1
        assert len(Q)-m+f==2
E=set.union(*P)
C=d['coloring']; assert len(C)==n and len(set(C))==7 and all(C[a]!=C[b]for a,b in E)
N=[{u:{b if u==a else a for a,b in page if u in(a,b)}for u in range(n)}for page in P]
L=[u for u in range(n)if len(N[0][u])+len(N[1][u])==11]
A=[defaultdict(set)for _ in P]
for u in L:
    for j,S in enumerate(N):
        for a,b in combinations(sorted(S[u]),2):
            if (a,b)not in E:A[j][a,b].add(u)
I=set(A[0])&set(A[1])
assert len(L)==24 and len(I)==30 and sum(len(A[0][e])*len(A[1][e])for e in I)==42
assert 12 in A[0][0,18] and 2 in A[1][0,18]
print('42 vertices, two planar layers, seven colours, 30 two-page nonedges and 42 choices of low intermediates.')
