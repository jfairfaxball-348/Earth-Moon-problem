import json,sys,networkx as nx
from itertools import combinations
for file in sys.argv[1:]:
 D=json.load(open(file));n=D['n'];E=set(map(tuple,D['edges']));m=len(E)
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
 # In a triangle-free induced subset, every module-local degree is <=2
 # because the complement restricted to a module is a matching.
 # All output bridge degrees <=4; private filler degrees local only.
 assert max(sum(v in e for e in D['bridges'])for v in range(n))<=4
 assert max(nx.core_number(G.subgraph(set(sum(D["anchors"],[])))).values())<=6
 # A triangle-free induced subgraph has no 7-core: first peel all non-anchors,
 # which have at most 2 local neighbours and at most 4 bridge neighbours.
 V=list(range(n));N=nx.DiGraph();a,b=n,n+1
 for i in V:
  N.add_edge(a,i,capacity=G.degree(i));N.add_edge(i,b,capacity=12)
 for u,v in E:N.add_edge(u,v,capacity=1);N.add_edge(v,u,capacity=1)
 mincut=100000;k=0
 for Q in combinations(V,3):
  if not all(e in E for e in combinations(Q,2)):continue
  for x in Q:N[a][x]['capacity']+=10000
  val,(S,T)=nx.minimum_cut(N,a,b);assert set(Q)<=S
  for x in Q:N[a][x]['capacity']-=10000
  k+=1;mincut=min(mincut,val)
  if val<2*m+24:raise SystemExit(('VIOLATION',file,val,S))
 print(file,'verified all induced Euler caps;',k,'forced triangles; min slack',(mincut-2*m-24)//2,flush=True)
