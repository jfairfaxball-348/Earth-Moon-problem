"""Six-hue Hall cut on a real exterior K7, with both literal pages."""
import itertools as it
import json
from pathlib import Path
import sys
from replay import rotations, clique8, check_chain

A,D,W=(json.loads(Path(f).read_text())for f in sys.argv[1:])
X=[]
for d,m,pages in ((A,194,[99,95]),(D,197,[99,98])):
    n=d['n']; E=set(map(tuple,d['edges'])); P=[set(map(tuple,p))for p in d['pages']]
    assert n==38 and m==len(E)==len(d['edges']) and d['status']=='CONTROL'
    assert P[0]|P[1]==E and not P[0]&P[1] and list(map(len,P))==pages
    assert len(d['rot'])==2 and all(0<=u<v<n for u,v in E)
    for p,r in zip(P,d['rot']):rotations(p,r,n)
    assert not clique8(E,n)
    w=d['word9']; assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    B={z for z in E if z[1]<31};assert len(B)==148
    assert B==set(map(tuple,W['donor']['edges']))
    check_chain(W['donor'],B,31)
    V=list(range(31,38)); assert {z for z in E if z[0]>=31}==set(it.combinations(V,2))
    s=d['blocked'];assert len(s)==31 and set(s)==set(range(9)) and all(s[u]!=s[v]for u,v in B)
    need={0,1} if d is A else {0,1,2}
    assert all(need<={s[u]for u in range(31)if (u,v)in E}for v in V)
    X.append((E,P))
(E,P),(F,Q)=X
pedges={(0,37),(3,34),(17,32)}
assert E|pedges==F and not (E&pedges)
assert Q[0]==(P[0]-{(2,15)})|{(17,32)}
assert Q[1]==P[1]|{(2,15),(0,37),(3,34)}
s=D['blocked']
def count(E):
    L=[set(range(9))-{s[u]for u in range(31)if (u,v)in E}for v in range(31,38)]
    return sum(len(set(z))==7 for z in it.product(*L))
assert count(E)==1752 and count(F)==0 and all(count(F-{e})==312 for e in pedges)
print('literal K7 exterior: 38/194 and 38/197 nine-colour controls; one old word 1752 -> 0, each tap deletion restores 312')
