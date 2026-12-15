"""Recheck the three Hall layouts and both native controls."""
from itertools import combinations
from pathlib import Path
import json,networkx as nx
R=Path(__file__).resolve().parent
def read(f):return json.loads((R/f).read_text())
def e(u,v):return tuple(sorted((u,v)))
def edges(D):
 n=D['n'];E=set(map(tuple,D['edges']))
 assert all(0<=u<v<n for u,v in E) and len(E)==len(D['edges'])
 return E
def word(D,k):
 w=D['word'+str(k)];assert len(w)==D['n'] and all(0<=u<k for u in w)
 assert all(w[u]!=w[v]for u,v in edges(D))
 return len(set(w))
def check_split(D):
 E=edges(D);P=list(map(lambda q:set(map(tuple,q)),D['pages']))
 assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E
 n=D['n']
 for j,Q in enumerate(P):
  H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(Q)
  assert nx.check_planarity(H)[0]
  Z=nx.PlanarEmbedding();Z.set_data(dict(enumerate(D['rot'][j])))
  assert {e(u,v)for u,v in Z.edges}==Q
  Z.check_structure()
 return list(map(len,P))
def assembly(F,n,m,a,linear):
 D=read(F); assert (D['n'],len(edges(D)))==(n,m)
 L=D['local'];A=D['anchors'];anchors=set(sum(A,[]))
 assert len(A)==len(L)==a+1 and len(anchors)==a
 assert sorted(sum(L,[])+list(anchors))==list(range(n))
 E=set();ports={u:[]for u in anchors}
 for q,W in zip(A,L):
  assert len(set(q))==3 and len(W)==7
  E.update({e(u,v)for u,v in combinations(q+W,2)}-{e(u,v)for u,v in zip(q,W)})
  for u,v in zip(q,W):ports[u].append(v)
 F={e(u,v)for W in ports.values()for u,v in combinations(W,2)}
 assert F==set(map(tuple,D['bridges'])) and E|F==edges(D)
 assert all(len(W) in (3,4)for W in ports.values())
 assert all(len(set(U)&set(V))<=1 for U,V in combinations(A,2))==linear
 assert word(D,10)==10
 H=nx.Graph();H.add_edges_from(edges(D));assert max(map(len,nx.find_cliques(H)))==7
 print('exact ten by Hall:',n,m,'linear',linear,'slack',6*n-12-m)
 return E,D
E,O=assembly('octahedral-55.json',55,312,6,False)
assembly('linear-latin-103.json',103,591,12,True)
D=read('octahedral-body-55.json');assert edges(D)==E and word(D,9)==7
print('native octahedral body:',check_split(D),'exact seven')
D=read('quiet-cluster-37.json'); assert (D['n'],len(edges(D)))==(37,174)
S=0;Z=D['quiet_outputs'];assert set(map(tuple,D['comparisons']))==set(combinations(Z,2))
A=(0,3,7);X=(1,2,6);P=list(map(lambda q:set(map(tuple,q)),D['pages']))
for i,M in enumerate(D['modules']):
 assert len(M)==10 and M[0]==S and M[1]==Z[i]
 assert not any(S in z or Z[i] in z for z in P[1]-set(combinations(Z,2)))
 L={e(u,v)for u,v in combinations(M,2)}-{e(M[a],M[x])for a,x in zip(A,X)}
 assert {z for z in edges(D)if set(z)<=set(M)}==L
assert word(D,9)==8
print('native quiet K4 bank:',check_split(D),'exact eight')
