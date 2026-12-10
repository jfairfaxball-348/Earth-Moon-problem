"""Pure geometric carrier for an odd ring with real adjacent tips."""
import json,gzip
from pathlib import Path
from itertools import combinations
import networkx as nx

def e(a,b):return tuple(sorted((a,b)))

def chart(E,n):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E))
 ok,R=nx.check_planarity(G);assert ok
 return [list(R.neighbors_cw_order(i))for i in range(n)]

def build(k):
 x,h,j=0,1,2
 p=list(range(3,3+k));u,v,s,t=range(3+k,7+k)
 wr={};n=7+k
 for z in [x]+p:
  for y in [h,j]:wr[y,z]=n;n+=1
 def leg(y,z,g):
  if g==0 or z in (s,t):return {e(y,z)}
  u=wr[y,z];return {e(y,u),e(u,z)}
 P=[set(),set()];Q=[]
 for i in range(k):
  a,b=p[i],p[(i+1)%k]
  L=[(u,v),(s,t)]
  C=[]
  for g in range(2):
   E=set().union(*(leg(y,z,g)for y in (h,j)for z in (x,a,b,*L[g])))
   E|={e(x,z)for z in L[g]}
   if (i==k-1)==bool(g):E.add(e(a,b))
   C.append(E);P[g]|=E
   for z in (a,b):
    assert not nx.check_planarity(nx.Graph(E|{e(x,z)}))[0]
  Q.append([sorted(q)for q in C])
 # Exact four: the odd p-cycle and h are an odd wheel; here is a 4-word.
 colour=[-1]*n;colour[h]=colour[j]=0;colour[x]=1
 for a in (u,v,s,t):colour[a]=2
 for i,a in enumerate(p):colour[a]=3 if i==k-1 else (1+i%2)
 for (y,z),w in wr.items():
  colour[w]=next(c for c in (1,2,3)if c!=colour[z])
 E=P[0]|P[1];assert not (P[0]&P[1]);assert len(E)==7*k+18 and n==3*k+9
 assert all(colour[a]!=colour[b]for a,b in E)
 assert all(e(h,a)in E for a in p)
 out=dict(k=k,n=n,pages=[sorted(q)for q in P],rot=[chart(q,n)for q in P],word=colour,
          x=x,poles=[h,j],ports=p,local=Q,foot=[u,v,s,t],subdivide=[(a,b,w)for (a,b),w in wr.items()])
 return out

if __name__=='__main__':
 D=[build(k)for k in (3,5,7,9)]
 print([(x['k'],x['n'],list(map(len,x['pages'])))for x in D])
 Path('native-all-sealed-odd-rings.json').write_text(json.dumps(D,separators=(',',':'))+'\n')
