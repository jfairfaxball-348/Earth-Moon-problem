import itertools as I,functools as F,random,concurrent.futures
sizes=(3,2,3,3,2);bag=[i for i,n in enumerate(sizes) for _ in range(n)];N=len(bag)
def near(u,v):return u!=v and (bag[u]-bag[v])%5 in (0,1,4)
def problem(x,y):
 gone=set() if y==-1 else {x}
 V=[v for v in range(N) if v not in gone];E=[p for p in I.combinations(V,2) if near(*p)]
 caps={v:sum(near(v,u) for u in range(N))-2+(int(v==x) if y==-1 else -int(near(v,x) and v!=y)) for v in V}
 return V,E,caps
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

W=[
(3,-1,[1,3,2,6,4,4,5,2,3,1,4,5,4],-1),
(5,-1,[2,4,3,1,2,6,5,3,1,3,5,4,5],1),
(0,3,[3,1,5,4,3,2,5,4,5,3,2,1],-1),
(3,4,[3,0,2,5,2,4,3,1,4,5,5,3],-1),
(3,5,[2,3,1,4,5,1,2,5,3,4,5,2],1),
(5,3,[2,1,3,5,3,4,3,2,1,4,4,5],1),
(5,6,[3,4,2,1,4,5,4,2,1,3,3,5],-1)]
if __name__=='__main__':
 for x,y,t,want in W:
  V,E,cap=problem(x,y);T=dict(zip(V,t))
  assert len(t)==len(V) and sum(t)==len(E) and all(0<=T[v]<=cap[v] for v in V)
  c=coefficient(V,E,T);assert c==want!=0
  print(x,y,t,c)
