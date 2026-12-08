"""Complete the C4 frame screen using the actual K2,6 face geometry."""
import itertools as it,json
from pathlib import Path
import networkx as nx
def check(V,E):
 return nx.check_planarity(G(V,E))[0]
def e(u,v):return tuple(sorted((u,v)))
def es(W):return {e(*f)for f in W}
def K(W):return es(it.combinations(W,2))
def G(V,E):
 g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(E);return g
V=list(range(10));core=[0,1,2,3,4,7];S=[5,6];R=[8,9];cross=es(it.product(S,R));F=K(V)-cross
C=es(it.product(R,core));slots=[(x,core[(i+1)%6])for i,x in enumerate(core)]
cnt=[0,0,0];found=[]
for spine in (0,1):
 B0=C|({(8,9)}if spine else set())
 for Q in range(64):
  if spine and Q&1:continue
  B1=B0|{e(*q)for i,q in enumerate(slots)if Q>>i&1}
  L=[(i,set(s))for i,W in enumerate(slots)for k in range(3)for s in it.combinations(W,k)if not(spine and i==0 and k==2)]
  for (i,A),(j,B) in it.product(L,repeat=2):
   for join in range(1+(i==j)):
    B2=B1|es(it.product([5],A))|es(it.product([6],B))|({(5,6)}if join else set())
    cnt[0]+=1
    if not 22<=len(B2)<=24:continue
    cnt[1]+=1
    E0=F-B2
    if not check(V,E0):continue
    cnt[2]+=1
    if not check(V,B2):continue
    assert all(not nx.has_path(G(V,E0),a,b)for a,b in cross)
    found.append([sorted(E0),sorted(B2)])
print('tested face patterns',cnt,'native frames',len(found),flush=True)

def partitions(a=(0,),m=1):
 if len(a)==10:
  yield a;return
 for j in range(m+1):yield from partitions(a+(j,),max(m,j+1))

S=[]
for p in partitions():
 if max(p)==0:continue
 R={(u,v)for u,v in F if p[u]!=p[v]}
 if len(R)>24:continue
 W=G(V,R);d={v:i for i,U in enumerate(nx.connected_components(W))for v in U}
 if any(p[u]==p[v] and d[u]==d[v]for u,v in cross):continue
 if not nx.check_planarity(W)[0]:continue
 S.append(p)
assert len(S)==8
for p in S:
 blocks=[{v for v in V if p[v]==j}for j in range(max(p)+1)]
 giant=max(blocks,key=len);outer=set(V)-giant
 assert outer and (outer<={5,6} or outer<={8,9})
assert cnt==[62784,177,0] and not found
print("Complete eight-partition frame cut proof")
