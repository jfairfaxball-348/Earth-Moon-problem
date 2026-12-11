"""Independent compact-marker checker; needs only stdlib and saved planar rotations."""
import gzip,json
from pathlib import Path
from rotation_replay import verify_pages,edge
from itertools import combinations
def words(n,E,cap=9):
 A=[set()for _ in range(n)]
 for a,b in E:A[a].add(b);A[b].add(a)
 q=sorted(range(n),key=lambda i:-len(A[i]));w=[-1]*n
 def go(j,k):
  if j==n:
   yield tuple(w)
   return
  v=q[j];Z={w[u]for u in A[v]}
  for c in range(min(cap,k+1)):
   if c not in Z:
    w[v]=c;yield from go(j+1,max(k,c+1))
  w[v]=-1
 yield from go(0,0)
def receiver(L):
 H={}
 def go(u,S):
  for c in L[u]-S:
   S.add(c)
   if c not in H or go(H[c],S):H[c]=u;return True
  return False
 return all(go(u,set())for u in range(len(L)))
def accepts(B,w):
 return receiver([set(range(9))-{w[v]for v in z}for z in B])
def input_data():
 p=Path(__file__).with_name('native_island_hall_9826.gz')
 return json.load(gzip.open(p,'rt'))['compact']
def compact(d):
 E=verify_pages(d);n=d['n'];M=d['marks'];m=len(M);assert M==list(range(m))
 U=list(range(m,n));assert all(edge(a,b)in E for a,b in combinations(U,2))
 B=[[v for v in M if edge(u,v)in E]for u in U]
 F={e for e in E if max(e)<m}
 W=list(words(m,F));V=[w for w in W if accepts(B,w)]
 C=(len(W),len(V));expected=(d['marker_orders'],d['marker_orders']-d['blocked']) if 'marker_orders' in d else tuple(d['computed'])
 assert C==expected
 W9=d['word9'];assert len(W9)==n and set(W9)==set(range(9)) and all(W9[a]!=W9[b] for a,b in E)
 return E,F,B,W,V
if __name__=='__main__':
 for d in input_data():
  N,F,B,W,V=compact(d);print(d['n'],len(N),len(W),len(V))
