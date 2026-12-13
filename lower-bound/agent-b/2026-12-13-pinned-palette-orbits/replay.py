"""Check the bounds and demonstrate pinned Kempe orbits on actual planar layers."""
from pathlib import Path
from itertools import combinations
from math import comb
import json
from rotcheck import planar_rotation
D=json.loads((Path(__file__).parent/'examples.json').read_text())
def canon(x):
 R={}
 return tuple(R.setdefault(a,len(R))for a in x)
def split(V,E):
 U=set(V);A={v:set()for v in U}
 for u,v in E:
  if u in V and v in V:A[u].add(v);A[v].add(u)
 while U:
  a=min(U);R={a};Q=[a]
  for u in Q:
   for v in sorted(A[u]-R):R.add(v);Q.append(v)
  U-=R
  yield R
def count(d):
 n=d['n'];Q=[set(map(tuple,p))for p in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 E=set.union(*Q);m=len(E);w=d['word'];assert len(w)==n and set(w)==set(range(9))
 assert all(w[u]!=w[v]for u,v in E);assert m<=6*n-12
 def measure(M):
  assert M<=set(range(n));Y={canon(w)};f0=0;counts=[]
  for a,b in combinations(range(9),2):
   V={u for u in range(n)if w[u]in (a,b)}
   W=list(split(V,E));F=[u for u in W if not u&M]
   if len(F)==len(W):F=F[:-1]
   f0+=len(F);counts.append(len(F))
   # Generate a bounded prefix sufficient to test distinct partitions
   # and the pinned restriction without producing an exponential artifact.
   for t in range(1,min(1<<len(F),64)):
    U=set.union(*(p for i,p in enumerate(F)if t>>i&1))
    v=tuple(a+b-x if i in U else x for i,x in enumerate(w))
    assert len(set(v))==9 and all(v[u]==w[u]for u in M)
    assert all(v[u]!=v[z]for u,z in E)
    y=canon(v);assert y not in Y;Y.add(y)
  z=9-len({w[u]for u in M})
  D=max(0,8*n-m-8*len(M)-comb(z,2))
  a,b=divmod(D,36)
  exact_orbit=1+sum((1<<i)-1 for i in counts);floor=(36+b)*(1<<a)-35
  assert f0>=D and exact_orbit>=len(Y) and exact_orbit>=floor
  return exact_orbit,floor,len(Y)
 t=measure(set());p=measure(set(d['marks']))
 print(d['name'],n,m,'unpinned',t,'pinned',p)
for d in D:count(d)
