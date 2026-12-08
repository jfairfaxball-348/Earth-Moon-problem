"""Replay the literal projection, inherited anti-rainbow facts and overlap bounds."""
import itertools as it,json
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def es(U):return set(map(tuple,U))
def K(V):return set(it.combinations(sorted(V),2))
def sheet(n,E,W):
 assert len(W)==n and all(len(L)==len(set(L))and all(0<=v<n and u!=v and u in W[v]for v in L)for u,L in enumerate(W))
 A={(u,v)for u,L in enumerate(W)for v in L};assert {e(u,v)for u,v in A}==E
 f=sum(not L for L in W)
 while A:
  u,v=start=min(A)
  while (u,v)in A:
   A.remove((u,v));L=W[v];u,v=v,L[(L.index(u)+1)%len(L)]
  assert (u,v)==start;f+=1
 U=set(range(n));c=0
 while U:
  T=[U.pop()];c+=1
  while T:
   for v in set(W[T.pop()])&U:U.remove(v);T.append(v)
 assert n-len(E)+f==2*c

D=Path(__file__).resolve().parent
x=json.loads((D/'actual-20-102-and-A-anti-rainbow.json').read_text())
y=json.loads((D.parent/'2026-12-08-one-actual-port-edge-makes-as-rainbow-relay'/'actual-rainbow-relay-21-108.json').read_text())
P=list(map(es,x['pages']));n=x['n'];M={int(u):v for u,v in x['map'].items()};r=tuple(x['drop'])
assert n==20 and M=={u:u-(u>1)for u in range(21)if u!=1}
for j,(F,R) in enumerate(zip(P,x['rotations'],strict=True),1):
 assert F=={e(M[u],M[v])for u,v in y['edges_part'+str(j)] if 1 not in (u,v) and (u,v)!=r}
 sheet(n,F,R)
F=P[0]|P[1];assert not P[0]&P[1] and len(F)==102 and x['ports']==[0,1]
c=x['nine'];assert len(c)==n and all(0<=k<9 for k in c) and all(c[u]!=c[v]for u,v in F)
assert all(len({e(u,0),e(u,1)}&F)==1 for u in range(2,n))
# The original relay's certified rank-nine body is retained intact.
Y=es(y['edges']);body=set(range(3,21))
assert F&K(range(2,n))=={e(M[u],M[v])for u,v in Y&K(body)}
assert any(K(U)<=Y for U in it.combinations(body,8))
# Both implicit pairs of the rainbow relay see the entire common rank body.
assert (0,1) in Y and all(sum(e(v,u)in Y for v in range(3))<=2 for u in body)
for q in (0,1):
 assert all(e(q,u) in Y or e(2,u) in Y for u in body)
a=x['anti'];A=es(a['edges']);P0=list(map(es,a['pages']));C0,C1=map(set,a['anchor_rank_sets'])
assert a['n']==12 and a['ports']==[0,1,2] and len(A)==58
assert not P0[0]&P0[1] and P0[0]|P0[1]==A and not K(range(3))&A
for A0,R0 in zip(P0,a['rotations'],strict=True):sheet(12,A0,R0)
L=set(range(3,12))
assert len(A&K(L))==33 and len(C0)==len(C1)==7 and C0<=L and C1<=L
assert K(C0)<=A and K(C1)<=A
assert all(e(v,g)in A for v in L for g in (1,2))
assert {v for v in L if e(0,v)not in A}=={7,8} and (7,8) in A
assert (7 not in C0 and 8 not in C1) or (8 not in C0 and 7 not in C1)
# With k shared interior labels, original union n=30-k and
# m=166-d. Nonzero overlap requires d>=6*k-2 to meet Euler.
for k in range(1,10):
 d=2*k+min(33,k*(k-1)//2)
 assert d<6*k-2
print('Verified native 20/102 projection, A anti-rainbow rotations, and all nonzero-overlap density inequalities.')
