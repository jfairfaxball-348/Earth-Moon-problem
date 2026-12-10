"""Exact optional interior spokes/chords for one centre or a joined pair."""
import itertools as I,random

def e(a,b):return tuple(sorted((a,b)))

def disk(boundary,z,forbid,start):
 F={};C=[];L=[];spokes={};top=start
 for i,a in enumerate(boundary):
  for j in range(i+2,len(boundary)):
   if i==0 and j==len(boundary)-1:continue
   b=boundary[j];g=e(a,b)
   if g in forbid:continue
   top+=1;F[g]=top;L.append((i,j,top))
 for i,v in enumerate(boundary):
  top+=1;spokes[i]=top;F[(v,z)]=top
 for (a,b,x),(c,d,y)in I.combinations(L,2):
  if a<c<b<d or c<a<d<b:C.append([-x,-y])
 for a,b,x in L:
  for i in range(a+1,b):
   for j in list(range(a))+list(range(b+1,len(boundary))):
    C.append([-x,-spokes[i],-spokes[j]])
 return F,C,top

def adjacent_pair_disk(U,x,y,B,top,include_link=True):
 F={};C=[];L=[];s=[];t=[];k=len(U)
 for i,a in enumerate(U):
  top+=1;s.append(top);F[(a,x)]=top
  top+=1;t.append(top);F[(a,y)]=top
 for i,u in enumerate(U):
  for j in range(i+2,k):
   if i==0 and j==k-1:continue
   p=e(u,U[j])
   if p in B:continue
   top+=1;v=top;F[p]=v;L.append((i,j,v))
 for (a,b,q),(c,d,r) in I.combinations(L,2):
  if a<c<b<d or c<a<d<b:C.append([-q,-r])
 # The joined seats must be in a common cell of the noncrossing dissection.
 for a,b,q in L:
  for i in range(a+1,b):
   for j in [*range(a),*range(b+1,k)]:
    C.extend([-q,-u,-v]for u,v in I.product((s[i],t[i]),(s[j],t[j])))
 # In that cell, y's contacts fit into a sector between consecutive x-spokes.
 # Zero or one x-spoke leaves a connected boundary arc with all sites.
 top+=1;one=top;opts=[one]
 C.extend([-one,-a,-b]for a,b in I.combinations(s,2))
 for i,j in I.permutations(range(k),2):
  arc=[];a=i
  while a!=j:
   a=(a+1)%k
   if a!=j:arc.append(a)
  top+=1;r=top;opts.append(r)
  C.append([-r,s[i]]);C.append([-r,s[j]])
  C.extend([-r,-s[a]]for a in arc)
  C.extend([-r,-t[a]]for a in range(k)if a not in arc and a not in (i,j))
 C.append(opts)
 if include_link:
  top+=1;F[(x,y)]=top;C.append([top])
 return F,C,top


def planar(V,E):
 import networkx as nx
 G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(E)
 return nx.check_planarity(G)[0]

def smoke():
 from pysat.solvers import Solver
 R=random.Random(57684)
 for k in (4,5,6):
  F,C,t=adjacent_pair_disk(tuple(range(k)),k,k+1,set(),0)
  X=list(F.items());root=k+2;B={e(u,(u+1)%k)for u in range(k)}|{(u,root)for u in range(k)}
  if k==4:masks=list(range(1<<(len(X)-1)))
  else:masks=[R.randrange(1<<(len(X)-1))for _ in range(3500)]
  with Solver(name='cadical195',bootstrap_with=C)as s:
   for m in masks:
    Q=[p for i,(p,j)in enumerate(X[:-1])if m>>i&1];target=B|set(Q)|{(k,k+1)}
    V=[j if m>>i&1 else -j for i,(p,j)in enumerate(X[:-1])]
    assert s.solve(assumptions=V)==planar(range(k+3),target),(k,m,Q)
  print('independent two-centre geometry smoke',k,len(masks))
if __name__=='__main__':smoke()
