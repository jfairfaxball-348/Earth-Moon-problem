"""Independently replayed row and exact column projections for 1415."""
from replay_saturated_two_gap import canon
from itertools import combinations
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from collections import Counter
import json,hashlib,sys
def h_atlas():
 Q=list(combinations(range(6),2));Z={}
 H=[set(combinations(U,2))for U in combinations(range(6),4)]
 for b in range(1<<len(Q)):
  if b.bit_count()<5:continue
  E={e for j,e in enumerate(Q)if b>>j&1}
  if any(E.isdisjoint(G)for G in H):continue
  key,_=canon(6,E);Z[key]=True
 return [(len(k),{(u+12,v+12)for u,v in k})for k in sorted(Z)]
R6=h_atlas()
assert len(R6)==117
C=range(6)

def run(item):
 idx,m,E0,body,mode=item
 X={(u-12,v-12)for u,v in E0};D=[sum(u in e for e in X)for u in C]
 G={u:{v for v in C if v!=u and tuple(sorted((u,v)))not in X}for u in C}
 pairs=tuple((u,v)for u,v in combinations(C,2)if v in G[u])
 tri=tuple(T for T in combinations(C,3)if all(v in G[u]for u,v in combinations(T,2)))
 PM=tuple((1<<u)|(1<<v)for u,v in pairs)
 TM=tuple(sum(1<<u for u in T)for T in tri)
 bridge=55-body-m;low=[5-x for x in D];slack=bridge-sum(low)
 if slack<0:return body,idx,m,False,None,0,0
 V=sorted(C,key=lambda u:(-len(G[u]),u))
 B=[None]*6;A=[None]*6
 tests=0;nodes=0
 subset=[tuple(u for u in C if w>>u&1)for w in range(64)]
 fail=[sum(1<<i for i,p in enumerate(PM)if p&w==p)for w in range(64)]
 @lru_cache(None)
 def independence(other):
  good=[m for m in range(64)if not fail[m]&other]
  return tuple(max(s.bit_count()for s in good if s&w==s)for w in range(64))
 def bound(count,F):
  alpha=independence(F)
  return all(sum(6-count[u]for u in U)<=6*alpha[w]for w,U in enumerate(subset))
 @lru_cache(None)
 def columns_allowed(req):
  return tuple(m for m in range(64)if not fail[m]&req and not any(t&m==t for t in TM))
 @lru_cache(maxsize=50000)
 def columns(r,req):
  P=columns_allowed(req)
  @lru_cache(None)
  def go(k,rem,start):
   if k==0:return () if not any(rem)else None
   if any(v>k or v<0 for v in rem):return None
   need=sum(1<<i for i in C if rem[i]==k)
   banned=sum(1<<i for i in C if not rem[i])
   for j in range(start,len(P)):
    m=P[j]
    if m&banned or m&need!=need:continue
    W=go(k-1,tuple(rem[i]-(m>>i&1)for i in C),j)
    if W is not None:return (m,*W)
   return None
  return go(6,r,0)
 def split(k):
  nonlocal nodes
  nodes+=1
  if k==6:
   Y=tuple(b-a for a,b in zip(A,B))
   F=sum(1<<i for i,(u,v)in enumerate(pairs)if Y[u]+Y[v]<6)
   G0=sum(1<<i for i,(u,v) in enumerate(pairs)if A[u]+A[v]<6)
   if mode=='rows':return tuple(A)if bound(A,F)and bound(Y,G0)else None
   if not bound(A,F)or not bound(Y,G0):return None
   fr=((1<<len(pairs))-1)^(F|G0)
   RA=tuple(6-a for a in A);RD=tuple(6-a for a in Y)
   s=fr
   while True:
    x=columns(RA,F|s)
    if x is not None:
     y=columns(RD,G0|(fr^s))
     if y is not None:return (tuple(A),x,y)
    if s==0:break
    s=(s-1)&fr
   return None
  u=V[k];b=B[u]
  for x in range(max(0,b-5),min(5,b)+1):
   if k==0 and x<b-x:continue
   if any(A[v] is not None and A[v]+x<6 and B[v]-A[v]+b-x<6 for v in G[u]):continue
   A[u]=x
   ok=True
   for T in tri:
    if u in T and all(A[v] is not None for v in T):
     l=sum(A[v]for v in T);h=sum(B[v]-A[v]for v in T)
     if min(l,h)<6:ok=False;break
   ans=split(k+1)if ok else None;A[u]=None
   if ans is not None:return ans
  return None
 def degree(k,rem):
  nonlocal tests
  if k==6:
   if rem:return None
   tests+=1;x=split(0)
   return None if x is None else (tuple(B),x)
  u=V[k]
  lo=max([0]+[6-low[u]-B[v]for v in G[u]if B[v] is not None])
  for x in range(lo,min(rem,10-low[u])+1):
   B[u]=low[u]+x
   ans=degree(k+1,rem-x);B[u]=None
   if ans is not None:return ans
  return None
 r=degree(0,slack)
 return body,idx,m,bool(r),r,tests,nodes
if __name__=='__main__':
 mode=sys.argv[1]if len(sys.argv)>1 else 'cols'
 assert mode in ('rows','cols')
 with ProcessPoolExecutor(3)as p:
  R=list(p.map(run,[(i,m,E,b,mode)for b in (30,31)for i,(m,E)in enumerate(R6)],chunksize=4))
 for b in (30,31):
  F=[r for r in R if r[0]==b]
  d={}
  for m in sorted({r[2]for r in F}):
   Q=[r for r in F if r[2]==m]
   d[m]=(sum(not r[3]for r in Q),len(Q))
  n=sum(not r[3]for r in F);assert n=={30:79,31:100}[b]
  print(b,d,'excluded',n,flush=True)
 x=json.dumps(R,separators=(',',':'))+'\n';print(hashlib.sha256(x.encode()).hexdigest())
