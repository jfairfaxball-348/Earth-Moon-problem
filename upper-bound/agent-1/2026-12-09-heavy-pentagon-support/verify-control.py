from itertools import combinations
from pathlib import Path
import json
D=Path(__file__).resolve().parent
x=json.loads((D/'c5-shore-control.json').read_text())
n=x['n']; P=[set(map(tuple,p))for p in x['pages']]
def edge(a,b):return min(a,b),max(a,b)
assert not P[0]&P[1]
for E,R in zip(P,x['rotations'],strict=True):
    assert len(R)==n
    darts={(a,b)for a,L in enumerate(R)for b in L}
    assert len(darts)==sum(map(len,R)) and all((b,a)in darts for a,b in darts)
    assert {edge(a,b)for a,b in darts}==E and all(0<=a<b<n for a,b in E)
    unseen=set(range(n))
    while unseen:
        Q=[unseen.pop()]
        for a in Q:
            for b in R[a]:
                if b in unseen:unseen.remove(b);Q.append(b)
        z={(a,b)for a in Q for b in R[a]}
        m=len(z)//2; f=int(not z)
        while z:
            a,b=o=min(z)
            while True:
                z.remove((a,b)); L=R[b]; a,b=b,L[(L.index(a)+1)%len(L)]
                if (a,b)==o:break
            f+=1
        assert len(Q)-m+f==2
E=set.union(*P)
T=set(range(4)); A=set(range(4,13)); z=13
assert n==14 and x['cut']==z
assert {e for e in E if set(e)<=T|{z}}=={(0,1),(1,2),(2,3),(0,z),(3,z)}
assert not any(edge(a,z)in E for a in A)
assert {edge(a,b)for a in T for b in A}<=E
assert all(sum(v in e for e in E)==11 for v in T)
F={e for e in E if set(e)<=A}
assert F=={(6,7),(8,9),(8,10),(9,10)}
assert {e for e in E if set(e)<=T}==set.union(*(set(map(tuple,p))for p in x['core_edges']))
def part(p):
    c=[{a}for a in T]
    for a,b in p:
        if a in T and b in T:
            Q=c[a]|c[b]
            for u in Q:c[u]=Q
    return c
C=[part(p)for p in P]
reach={a:[{min(C[i][b])for b in T if edge(a,b)in P[i]}for i in (0,1)]for a in A}
forced={edge(a,b)for a,b in combinations(sorted(A),2)if all(reach[a][i]&reach[b][i]for i in (0,1))}
assert forced==F==set(map(tuple,x['forced']))
assert [sum((edge(t,a)in P[0])<<t for t in T)for a in sorted(A)]==x['contact_masks']
assert max(k for k in range(1,len(A)+1)if any(not set(combinations(U,2))&F for U in combinations(sorted(A),k)))==6
w=[3,4,3,4,0,0,0,1,0,1,2,0,0,0]
assert all(w[a]!=w[b]for a,b in E) and len(set(w))==5
assert set(combinations([0,1,8,9,10],2))<=E
print(n,len(E),list(map(len,P)),'exact chi=5; four support edges, alpha 6; all forced edges present')
