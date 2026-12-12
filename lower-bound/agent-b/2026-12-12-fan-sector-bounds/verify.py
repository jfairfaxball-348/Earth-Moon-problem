from itertools import combinations
from pathlib import Path
from rotation_replay import edge,verify_pages
import json

def K(V):
    return {edge(a,b) for a,b in combinations(sorted(V),2)}
def cyc(V):
    V=list(V)
    return {edge(a,b)for a,b in zip(V,V[1:]+V[:1])}
def not_cohabit(cycle,T,U):
    L=len(cycle);idx=sorted(cycle.index(x)for x in T)
    intervals=[{cycle[i%L]for i in range(a,b+1)}for a,b in zip(idx,idx[1:]+[idx[0]+L])]
    return all(not U<=I for I in intervals)

D=json.loads(Path(__file__).with_name('boards.json').read_text())
for k,d in [(5,D['five']),(6,D['six'])]:
    A,B=verify_pages(d)
    S=set(range(k));p,q=k,k+1
    U=K(S)
    assert A&B==set() and (A|B)&U==U
    assert {edge(u,v)for u in S for v in (p,q)}<=A
    assert A&U==cyc(range(k)) and B&U==U-cyc(range(k))
    assert all(edge(w,u)in A|B for w in range(k+2,d['n']) for u in S if k==5 or u)
    assert len(A|B)==(30 if k==5 else 32)
print('Sharp native five- and six-fan layouts checked.')

C=[0,2,4,1,3]
S=set(C)
F=[S-{i,(i+1)%5} for i in range(5)]
assert all(not_cohabit(C,T,U)for T in F for U in F)
print('Five-leaf complementary pentagon: at most one compulsory star per side.')

Q=[(0,2,4),(1,3,5),(1,4,2,5),(0,3,5,2),(0,3,1,4)]
# Each pair missing from a four-cycle is one of the three matching edges.
quad=[set(P)for P in Q if len(P)==4]
assert set(map(frozenset,quad))=={frozenset(range(6))-{i,i+3}for i in range(3)}
assert all(K(P)&(K(range(6))-cyc(range(6)))==cyc(P)for P in Q)
assert all(len(set(P)&set(R))<=2 for P,R in combinations(Q,2))
G=[set(range(1,6))-{i,i+1}for i in range(1,5)]
assert [sum(T<=set(P)for P in Q)for T in G]==[0,1,1,0]
C=[1,4,2,5]
assert all(not_cohabit(C,T,U)for T in G[1:3]for U in G[1:3])
assert all(not any(set(range(6))-{0,i}<=set(P)for P in Q)for i in (1,5))
print('Six-leaf complementary prism: incompatible compulsory sectors for the two probes.')

V=set(range(11));Z=K(V)-{(0,3),(0,4),(1,3),(1,4),(2,3),(2,5)}
for size in (3,4,5):
    for X in combinations(sorted(V),size):
        Y=V-set(X)
        assert any(all(edge(u,v)in Z for u in U for v in W)
                for U in combinations(X,3)for W in combinations(sorted(Y),3))
pairs={(0,4),(1,4),(2,5)}
assert {frozenset(X)for k in(1,2)for X in combinations(V,k)
        if all(set(f)&set(X)for f in pairs)}=={frozenset((2,4)),frozenset((4,5))}
for p,q,S,U in [(2,4,{6,7,8,9,10},{0,1,3,5}),(4,5,{3,6,7,8,9,10},{0,1})]:
    assert K(S)|{edge(v,u)for v in (p,q)for u in S}<=Z
    assert {edge(v,u)for v in U for u in S-{3}}<=Z
print('Repeated-private tile: both necessary two-site exterior cuts ruled out.')
def fan(p,q,S):
    return K(S)|{edge(u,v)for u in S for v in (p,q)}<=Z
U=set(range(6,11))
for p,q,S,w in [(0,2,U|{1},5),(0,5,U|{1},2),(0,1,U|{5},3),
                  (4,0,U|{5},1),(4,1,U|{5},0),(4,3,U|{5},0)]:
    assert fan(p,q,S) and K(S|{w})<=Z
for u in U:
    S=(U-{u})|{3,5}
    assert fan(4,u,S) and {edge(r,v)for r in (0,1)for v in S-{3}}<=Z
print('Two ordinary seams must be the repeated pair, and tail 4 must be literally isolated.')

for j,d in enumerate(json.loads(Path(__file__).with_name('apertures.json').read_text())):
    A=verify_pages(d)
    R={0,1,2};S=set(range(11))-R;H=A[0]|A[1]
    assert len(H)==47 and K(S)|K(R)<=H and (len(A[0]),len(A[1])) in ((23,24),(24,23),(25,22),(26,21),(27,20))
    w=d['word9']
    assert len(w)==11 and len(set(w))==8 and all(w[u]!=w[v]for u,v in H)
    if j==0:
        assert d['name']=='repeated' and tuple(map(len,A))==(23,24)
        assert [{u for u in S if edge(r,u)not in H}for r in sorted(R)]==[{3,4},{3,4},{3,4,5,6}]
    for h in (0,1):
        Q=A[h]|{(u,11)for u in R}
        assert verify_pages(dict(n=12,pages=[sorted(Q),[]],rot=[d[f'coface{h}'],[[]for _ in range(12)]]))==[Q,set()]
print('Native 47-edge quotas: actual K8, two cofacial root apertures, and explicit eight-words.')
