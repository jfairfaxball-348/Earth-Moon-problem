from pathlib import Path
from itertools import combinations,product
import json
D=Path(__file__).resolve().parent
x=json.loads((D/'proper-degree13-control.json').read_text());n=x['n']
P=[set(map(tuple,q))for q in x['pages']]
assert not P[0]&P[1] and n==14
for Q,R in zip(P,x['rotations'],strict=True):
    X={(a,b)for a,L in enumerate(R)for b in L}
    assert len(R)==n and len(X)==sum(map(len,R)) and all((b,a)in X for a,b in X)
    assert {tuple(sorted((a,b)))for a,b in X}==Q and all(0<=a<b<n for a,b in Q)
    pending=set(range(n))
    while pending:
        L=[pending.pop()]
        for u in L:
            for v in R[u]:
                if v in pending:pending.remove(v);L.append(v)
        F={(a,b)for a in L for b in R[a]};m=len(F)//2;faces=int(not F)
        while F:
            a,b=o=min(F)
            while True:
                F.remove((a,b));N=R[b];a,b=b,N[(N.index(a)+1)%len(N)]
                if (a,b)==o:break
            faces+=1
        assert len(L)-m+faces==2
T=set(range(4));z=13;A=x['clique1'];B=x['clique2'];E=set.union(*P)
assert A==list(range(4,9)) and B==list(range(9,13))
assert E==set(combinations(A,2))|set(combinations(B,2))|set(product(T,A+B))|{(0,1),(1,2),(2,3),(0,z),(3,z)}
assert all(sum(u in ed for ed in E)==11 for u in T)
assert set(combinations([0,1,*A],2))<=E
w=[5,6,5,6,0,1,2,3,4,0,1,2,3,0]
assert set(w)==set(range(7)) and all(w[a]!=w[b]for a,b in E)
Q=[]
for L in P:
    U=T|{z}; C={u:{u}for u in U}
    for a,b in L:
        if a in U and b in U:
            J=C[a]|C[b]
            for v in J:C[v]=J
    Q.append({a:{min(C[u])for u in U if (min(a,u),max(a,u))in L}for a in A+B})
assert not any(all(L[a]&L[b]for L in Q)for a,b in product(A,B))
print('14/57, exact seven, checked layers',list(map(len,P)),'and no cross pair routes through the five-site rim in both pages')
