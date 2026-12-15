"""Verify the complementary annuli, receiver wheel, and conditional K6 cut."""
from itertools import combinations, product
import json
from pathlib import Path
import sys
from replay import rotations, clique8, check_chain

A,D=(json.loads(Path(f).read_text()) for f in sys.argv[1:])
Ps=[]
for G,want_n,want_p in [(A,36,[91,90]),(D,37,[95,95])]:
    n=G['n']; P=[set(map(tuple,p)) for p in G['pages']]; E=set(map(tuple,G['edges']))
    assert n==want_n and G['status']=='CONTROL' and list(map(len,P))==want_p
    assert P[0]|P[1]==E and not P[0]&P[1]
    assert len(E)==len(G['edges']) and all(0<=u<v<n for u,v in E)
    for p,r in zip(P,G['rot']): rotations(p,r,n)
    assert not clique8(E,n)
    w=G['word9']; assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    Ps.append(P)
p,q=Ps; B={z for s in p for z in s if z[1]<31}
assert B==set(map(tuple,D['donor']['edges'])) and len(B)==148
check_chain(D['donor'],B,31)
assert [q[i]-p[i]for i in (0,1)]==[{(u,36)for u in (11,14,15,21)},{(v,36)for v in range(31,36)}]
assert all(p[i]<=q[i] for i in (0,1))
def cyc(L):return {tuple(sorted((u,v)))for u,v in zip(L,L[1:]+L[:1])}
for i,C in enumerate(A['exterior_cycles']):
    F=A['mount_faces'][i]
    assert set(C)==set(range(31,36)) and len(C)==5
    assert cyc(C)=={z for z in p[i]if z[0]>=31}
    assert cyc(F)<={z for z in p[i]if z[1]<31}
    cross={z for z in p[i]if z[0]<31<=z[1]}
    assert len(cross)==len(F)+5 and all(u in F and v in C for u,v in cross)
E=q[0]|q[1];w=D['blocked'];assert len(w)==31 and all(w[u]!=w[v]for u,v in B)
L=[set(range(9))-{w[u]for u in range(31) if (u,v) in E}for v in range(31,37)]
T={(u-31,v-31)for u,v in E if u>=31}
assert T==set(combinations(range(6),2))
assert L==[{4,5,6,7,8},{4,6,7,8},{4,5,6,7,8},{4,6,7,8},{4,5,6,7,8},{4,5,6,7,8}]
def ct(S):return sum(all(x[u]!=x[v]for u,v in S)for x in product(*L))
assert ct(T)==0 and sorted({ct(T-{e})for e in T})==[72,96]
print('36/181 and 37/190 planar pairs, K8-free, exact nine; all 15 comparisons are essential on the saved board word')
