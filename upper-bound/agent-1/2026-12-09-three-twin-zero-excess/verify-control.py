import itertools as I
import json
from pathlib import Path
D=Path(__file__).resolve().parent
x=json.loads((D/'whole-k3-zero-native.json').read_text()); n=x['n']; P=[set(map(tuple,q))for q in x['pages']]
assert n==12 and not P[0]&P[1]
for Q,R in zip(P,x['rotations'],strict=True):
    assert len(R)==n
    darts={(a,b)for a,L in enumerate(R)for b in L}
    assert len(darts)==sum(map(len,R)) and all((b,a)in darts for a,b in darts)
    assert {tuple(sorted((a,b)))for a,b in darts}==Q and all(0<=a<b<n for a,b in Q)
    unseen=set(range(n))
    while unseen:
        L=[unseen.pop()]
        for a in L:
            for b in R[a]:
                if b in unseen:unseen.remove(b);L.append(b)
        W={(a,b)for a in L for b in R[a]}
        m=len(W)//2; f=int(not W)
        while W:
            a,b=o=min(W)
            while True:
                W.remove((a,b)); N=R[b];a,b=b,N[(N.index(a)+1)%len(N)]
                if (a,b)==o:break
            f+=1
        assert len(L)-m+f==2
T=set(x['core']); A=set(x['firstA']);B=set(x['secondA'])
assert T==set(range(3)) and A==set(range(3,8)) and B==set(range(8,12))
E=set.union(*P)
assert E==set(I.combinations(sorted(T|A),2))|set(I.combinations(sorted(T|B),2))
w=x['word']
assert set(w)==set(range(8)) and all(w[a]!=w[b]for a,b in E)
assert all(sum(t in e for e in E)==11 for t in T)
assert len(set.union(*(set(range(6))for a in A),*(set(range(6,11))for b in B)))==11
assert all(6==2+sum(a in e and set(e)<=A for e in E)for a in A)
assert all(5==2+sum(b in e and set(e)<=B for e in E)for b in B)
print('12/46, two planar layers, exact eight colours; high-list demands 6+5 fit eleven.')
