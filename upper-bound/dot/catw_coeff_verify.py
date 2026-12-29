"""Independent exact integer coefficients for one-high Catlin list lemma."""
import itertools as I, functools as F, random, concurrent.futures
N=15
def near(u,v):return u!=v and (u//3-v//3)%5 in (0,1,4)
def problem(x,y):
 gone={0} if x==-1 else {0,x}
 V=[v for v in range(N) if v not in gone]
 E=[(u,v) for u,v in I.combinations(V,2) if near(u,v)]
 cap={v:6-int(near(v,0) and not(x==-1 and v==y))-int(x!=-1 and near(v,x) and v!=y) for v in V}
 return V,E,cap
def coefficient(V,E,target):
 n=len(V);idx={v:i for i,v in enumerate(V)};adj=[[] for _ in V];deg=[0]*n
 for u,v in E:
  a,b=idx[u],idx[v];adj[a].append(b);deg[a]+=1;deg[b]+=1
 @F.lru_cache(None)
 def rec(i,r):
  if i==n:return int(not any(r))
  out=adj[i];k=r[0]
  if k<0 or k>len(out):return 0
  r=list(r[1:]);s=0
  choices=[j-i-1 for j in out]
  # assign len(out)-k edges to later endpoints (minus sign)
  z=len(out)-k
  for S in I.combinations(choices,z):
   if any(r[j]==0 for j in S):continue
   for j in S:r[j]-=1
   s+=rec(i+1,tuple(r))
   for j in S:r[j]+=1
  return (-1 if z%2 else 1)*s
 return rec(0,tuple(target[v] for v in V))
# Explicit nonzero witnesses found by the search; no randomness in replay.
W=[
(-1,1,[6,3,2,4,5,6,1,5,6,2,3,4,3,2],1),
(-1,3,[5,1,6,3,4,2,6,4,3,2,6,5,4,1],1),
(1,2,[5,2,1,4,5,4,6,3,6,1,4,3,1],2),
(1,3,[4,5,4,1,4,5,1,5,4,6,1,2,3],1),
(3,1,[5,4,1,2,5,4,2,6,5,3,4,3,1],1),
(3,4,[4,2,5,2,4,3,2,6,2,5,4,1,5],-1),
(3,6,[2,4,1,3,6,3,5,2,6,3,5,3,2],1),
(6,7,[5,4,3,0,1,6,2,5,4,3,4,2,5],1),
(6,9,[5,4,1,2,3,5,4,6,3,4,2,4,1],-1)]
if __name__=='__main__':
 for x,y,t,want in W:
  V,E,cap=problem(x,y);assert len(t)==len(V) and sum(t)==len(E)
  T=dict(zip(V,t));assert all(0<=T[v]<=cap[v] for v in V)
  c=coefficient(V,E,T);assert c==want!=0
  print(x,y,t,c)
