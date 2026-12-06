"""Pinned two-clique-mask atlas for saturated five-gap cores at J=9 or 10."""
from replay_saturated_two_gap import *
from pathlib import Path

def atlas48(j):
 assert j in (9,10)
 M={};T=Counter()
 def add(E,kind):
  assert len(E)==48 and all(sum(v in e for e in E)>=5 for v in C)
  code=canon(21,E|K);assert code is not None
  old=M.setdefault(code[0],(kind,sorted(E)))
  assert old[0]==kind
  T[kind]+=1
 if j==10:
  for U,V in ((A,B),(B,A)):
   B0=F|{ed(u,v)for u,v in product(U[:2],V)}
   for D0 in product(D,repeat=3):
    add(B0|{ed(u,v)for u,v in zip(U[2:],D0)},2)
 else:
  # No five-D mask: a two-D mask is necessary. All four D rows
  # attach to the same incomplete A row. The other retained A
  # vertex is a full row. Each of the three removed A vertices
  # must be supported by the remaining AB edges.
  for U,V in ((A,B),(B,A)):
   B0=F|{ed(U[0],v)for v in V}|{ed(U[1],v)for v in D[:4]}
   J=tuple(ed(u,v)for u,v in product(U[1:],V))
   for L in combinations(J,4):
    if all(any(u in e for e in L)for u in U[2:]) and sum(U[1]in e for e in L)<=1:
     add(B0|set(L),0)
  # With a five-D mask the sole retained D row contains all four
  # D bridges and the residual rectangular cross block is complete.
  for k in range(5):
   a,b=k,4-k
   U=F|{ed(D[0],v)for v in (*A[:a],*B[:b])}
   J=set(product(A[a:],B[b:]))
   for L in combinations(sorted(set(product(A,B))-J),9-len(J)):
    add(U|J|set(L),1)
 print('generated',j,len(M),dict(T),flush=True)
 return list(M.values())


from replay_five_to_seven_sparse import gaps,work
from replay_four_gap_saturated import atlas_bodies
from concurrent.futures import ProcessPoolExecutor

def both_nonclique():
 info={}
 for m in (30,31,32):
  Q=atlas_bodies(m)
  info[m]=[(10-sum(u in A and v in A for u,v in E),sum(max(0,5-sum(u in e for e in E))for u in A))for E in Q]
 nonempty=[]
 for a in info:
  for b in info:
   j=63-a-b
   if j<0:continue
   U=[x for x in info[a]if x[0]<=33-b and x[1]<=j]
   V=[x for x in info[b]if x[0]<=33-a and x[1]<=j]
   if U and V:
    assert (a,b,j)==(30,30,3) and set(U+V)=={(1,3)}
    nonempty.append((a,b))
 assert nonempty==[(30,30)]
 print('both nonclique: only (30,30), one missing pair on each side')
 print('three bridges cannot serve the six other vertices and link the two missing pairs')

def main():
 import sys
 k=sys.argv[1]
 if k=='both':both_nonclique();return
 j=int(k);Z=atlas48(j);G=gaps(5);T=Counter();C0={}
 with ProcessPoolExecutor(3)as p:
  for _,_,c,out in p.map(work,((G,48,i,q)for i,q in enumerate(Z)),chunksize=2):
   T.update(c)
   for q in out:
    E=set(map(tuple,q['edges']));s,P=canon(26,E)
    if s not in C0:
     K,_=try9(E);assert K is not None
     C0[s]=(E,P,K)
    E1,Q,K=C0[s]
    R=dict(zip(Q,P));assert {ed(R[u],R[v])for u,v in E1}==E
    assert sorted(R[v]for L in K for v in L)==list(range(26))
    assert all(ed(R[u],R[v])not in E for L in K for u,v in combinations(L,2))
 print('final',j,len(Z),sum(v for k,v in T.items()if k.endswith(':LINK')),
       sum(v for k,v in T.items()if k.endswith(':COLOUR')),len(C0))
if __name__=='__main__':main()
