"""Pure replay of the original-piece owner obstruction and a quiet ownership."""
from pathlib import Path
from collections import defaultdict
from itertools import combinations
import json
def edge(u,v):return tuple(sorted((u,v)))
def clique(L):return set(combinations(sorted(L),2))
def partition(Q,n):
 O=[{tuple(e)for e in p}for p in Q]
 assert len(O)==2 and not O[0]&O[1]
 assert all(0<=u<v<n for p in O for u,v in p)
 return O
def path(F,x,y):
 Q=defaultdict(set)
 for a,b in F:Q[a].add(b);Q[b].add(a)
 R={x:None};A=[x]
 for u in A:
  if u==y:
   L=[y]
   while R[L[-1]]is not None:L.append(R[L[-1]])
   return L[::-1]
  for v in sorted(Q[u]):
   if v not in R:R[v]=u;A.append(v)
def returns(P,boxes,n):
 for k,J in enumerate(boxes):
  B=set(J.values())
  for a,b in [(0,1),(2,3)]:
   u,v=J[a],J[b];outside=set(range(n))-B|{u,v}
   for h,Q in enumerate(P):
    X=path([e for e in Q if set(e)<=outside],u,v)
    if X:yield k,(a,b),h,X
if __name__=='__main__':
 D=json.loads(Path(__file__).with_name("graph.json").read_text());r=D["ring"];n=r["n"];E={tuple(x)for x in r["edges"]};assert n==110 and len(E)==645
 w=r["word10"];assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
 P,N=r["positive"],r["negative"];Q=partition(P["pages"],10);R=partition(N["pages"],12)
 assert set.union(*Q)==clique(range(10))-{(0,1),(2,3)}
 assert set.union(*R)=={tuple(e)for e in N["edges"]}
 X=[{int(a):b for a,b in j.items()}for j in r["positive_maps"]]
 Y=[{int(a):b for a,b in j.items()}for j in r["negative_maps"]]
 assert len(X)==5 and len(Y)==10
 parts=[ [{edge(M[u],M[v])for u,v in q}for q in P0]for z,L,P0 in [(0,X,Q),(1,Y,R)]for M in L]
 assert set.union(*(p for P0 in parts for p in P0))==E
 owner=defaultdict(list);A=defaultdict(list)
 for i,P0 in enumerate(parts):
  for h,R0 in enumerate(P0):
   for e in R0:owner[e].append((i,h))
 for e,L in owner.items():
  i,h=L[0]
  for j,k in L[1:]:
   A[i].append((j,h^k,e));A[j].append((i,h^k,e))
 f={0:0};walk=[0]
 for i in walk:
  for j,t,e in A[i]:
   b=f[i]^t
   if j in f:assert f[j]==b
   else:f[j]=b;walk.append(j)
 assert len(f)==len(parts)==15
 L=[set.union(*(p[h^f[i]]for i,p in enumerate(parts)))for h in (0,1)]
 assert not L[0]&L[1] and set.union(*L)==E
 ret=list(returns(L,X,n));assert ret
 print("the original piece owners, unique up to a global sheet swap, have an exterior return:",ret[0])
 S=partition(D["quiet_pages"],n)
 assert set.union(*S)==E and not list(returns(S,X,n))
 print("free owners satisfy all twenty quiet tests, not asserted planar",list(map(len,S)))
