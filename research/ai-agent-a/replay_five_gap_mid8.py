from replay_saturated_two_gap import *
from replay_three_gap_saturated import parts
from pathlib import Path

@lru_cache(None)
def rows(k,s,z):
 if not k:return ((),)if s==0 else ()
 Q=[]
 for x in range(z,32):
  m=x.bit_count()
  if m<=s and s-m<=5*(k-1):
   for L in rows(k-1,s-m,x):Q.append((x,*L))
 return tuple(Q)

def atlas48(j=8):
 assert j==8
 Z={};N=Counter()
 def add(P,t):
  assert len(P)==48 and all(sum(u in e for e in P)>=5 for u in C)
  a=canon(21,P|K);assert a is not None
  Z.setdefault(a[0],(t,sorted(P)));N[t]+=1
 def ABrows(U,V,X):
  Q=tuple(sum(((x>>(4-i))&1)<<(4-j)for j,x in enumerate(X))for i in range(5))
  if tuple(sorted(Q))!=Q:return None
  if any(z==0 for z in Q):return None
  return {ed(u,v)for u,x in zip(U,X)for i,v in enumerate(V)if x>>(4-i)&1}
 for U,V in ((A,B),(B,A)):
  # A D-facing gap uses all five bridges at one core vertex.
  P=F|{ed(U[0],d)for d in D[1:]}
  for a in range(32):
   for R in rows(4,8-a.bit_count(),1):
    L=ABrows(U,V,(a,*R))
    if L is not None:add(P|L,0)
  # A two-D mask leaves a full opposite row and each of its
  # four retained D vertices sees the other retained A vertex.
  P0=F|{ed(U[0],d)for d in D[:4]}|{ed(U[1],v)for v in V}
  Q=[ed(u,v)for u,v in product((U[0],*U[2:]),V)]
  for Z0 in combinations(Q,3):
   W=[u for u in U[2:]if all(u not in e for e in Z0)]
   if len(W)>1:continue
   for q in product(D,W if W else (*U,*V)):
    e=ed(*q)
    if e not in P0:add(P0|set(Z0)|{e},1)
  # A five-D mask where the retained D vertex sees a whole K5.
  P=F|{ed(D[0],u)for u in U}
  for R in rows(5,8,0):
   J=ABrows(U,V,R)
   if J is not None:add(P|J,2)
 # Other five-D masks: force the missed retained rectangle and
 # complete the remaining AB/D bridges with degree requirements.
 for h in (4,5):
  for a in range(6):
   b=h-a
   if not 0<=b<=5 or not a*b:continue
   P0=F|{ed(D[0],u)for u in (*A[:a],*B[:b])}
   J=set(product(A[a:],B[b:]))
   if len(J)>8:continue
   for T in combinations(sorted(set(product(A,B))-J),8-len(J)):
    R=P0|J|set(T)
    W=[u for u in A+B if sum(u in e for e in R)<5]
    if len(W)>5-h:continue
    if h==5:add(R,2);continue
    for z in product(D[1:],W if W else A+B):add(R|{ed(*z)},2)
 print('atlas',j,len(Z),dict(N),flush=True)
 return list(Z.values())

from replay_five_gap_saturated_high import outsider_gaps,work
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
 Z=atlas48();G=outsider_gaps()[5];C0={};T=Counter()
 with ProcessPoolExecutor(3)as pool:
  for _,_,c,out in pool.map(work,((G,i,(2,E))for i,(typ,E)in enumerate(Z)),chunksize=3):
   T.update(c)
   for q in out:
    E=set(map(tuple,q['edges']));z,perm=canon(26,E)
    if z not in C0:
     P,_=try9(E)
     assert P is not None
     C0[z]=(E,perm,P)
    E1,Q,P=C0[z];m=dict(zip(Q,perm))
    assert {ed(m[u],m[v])for u,v in E1}==E
    assert sorted(m[u]for L in P for u in L)==list(range(26))
    assert all(ed(m[u],m[v])not in E for L in P for u,v in combinations(L,2))
 outcome=(len(Z),sum(v for k,v in T.items()if k.endswith(':LINK')),
          sum(v for k,v in T.items()if k.endswith(':COLOUR')),len(C0))
 assert outcome==(912,136705,20085,6100),outcome
 print('verified',outcome)
