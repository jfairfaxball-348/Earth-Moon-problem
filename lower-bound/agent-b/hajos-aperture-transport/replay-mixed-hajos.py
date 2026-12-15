"""Replay native Hajós-chain certificates, with analytical lower bound in companion note."""
import json,sys
import networkx as nx
from itertools import combinations
C=[0,2,15,20,5];K=list(range(37,43));U=set(C+K);index={v:i for i,v in enumerate(C+K)}
A=json.load(open(sys.argv[1]))
S=lambda e:tuple(sorted(e))
F=[{S([index[v]for v in e])for e in p}for p in A['pages']]
F0={S((i,(i+1)%5))for i in range(5)}|set(combinations(range(5,11),2))|set((i,j)for i in range(5)for j in range(5,11))
assert F[0]|F[1]==F0 and not F[0]&F[1]
def verify_w(W,k,n,E):
 assert len(W)==n and set(W)<=set(range(k))
 assert all(W[u]!=W[v]for u,v in E)
for path in sys.argv[2:]:
 B=json.load(open(path));r=len(B['stages'])+1;n=B['n'];N=11
 P=[p.copy()for p in F]
 for z in B['stages']:
  j=z['page'];e=tuple(z['remove']);g=tuple(z['join']);L=z['labels'];Q=F[::-1] if z['flip'] else F
  x,y=z.get("fresh_remove",(5,6));h=L[x];t=g[0];b=L[y]
  assert len(set(L))==11 and sorted(v for v in L if v!=h)==list(range(N,N+10))
  assert h<N and t<N and h!=t and g==(t,b) and S((h,t))==e
  assert e in P[j] and (x,y) in Q[j]
  P[j].remove(e)
  for i,q in enumerate(Q):
   P[i]|={S((L[u],L[v]))for u,v in q if (u,v)!=(x,y)}
  P[j].add(g);N+=10
 E=P[0]|P[1]
 assert P==[set(map(tuple,p))for p in B['pages']]
 assert len(E)==len(B['edges']) and E==set(map(tuple,B['edges'])) and not P[0]&P[1]
 assert N==n==10*r+1 and len(E)==49*r+1 and 6*n-12-len(E)==11*r-7
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
 assert max(map(len,nx.find_cliques(G)))==7 and max(dict(G.degree()).values())<n-1
 for p,R in zip(P,B['rot']):
  t=nx.PlanarEmbedding();t.set_data(dict(enumerate(R)));t.check_structure()
  assert {S(e)for e in t.edges}==p
 assert B['status']=='CONTROL'
 verify_w(B['word9'],9,n,E)
 if r==2:
  W=B['edge_deleted_word8'];assert len(W)==len(E)
  for e,w in zip(sorted(E),W):verify_w(w,8,n,E-{e})
 print(n,len(E),list(map(len,P)),11*r-7)
