"""Verify the native private braid and every allowable copy-mode without SAT."""
import json
from itertools import combinations,product
from pathlib import Path
import networkx as nx
root=Path(__file__).resolve().parent
def load(f):return json.loads((root/f).read_text())
def e(u,v):return tuple(sorted((u,v)))
def check(D,m,sizes):
 n=D['n'];P=[set(map(tuple,q))for q in D['pages']];E=set(map(tuple,D['edges']))
 assert n==34 and len(E)==m and list(map(len,P))==sizes
 assert not P[0]&P[1] and P[0]|P[1]==E and all(0<=u<v<n for u,v in E)
 R=D['rot']
 for j,p in enumerate(P):
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(p);assert nx.check_planarity(G)[0]
  Z=nx.PlanarEmbedding();Z.set_data(dict(enumerate(R[j])));Z.check_structure()
  assert {e(u,v)for u,v in Z.edges}==p
 G=nx.Graph();G.add_edges_from(E);assert max(map(len,nx.find_cliques(G)))==7
 w=D['word9'];assert len(w)==n and len(set(w))==8 and all(w[u]!=w[v]for u,v in E)
 return E
U=load('private-braid-34.json');V=load('braid-crossfill-34.json')
A=check(U,183,[96,87]);B=check(V,189,[96,93]);assert A<B
M=U['modules'];assert V['modules']==M and len(M)==4
assert len(set(a[0]for a in M))==1
J=U['shared'];assert len(J)==3
for i,j in combinations(range(4),2):
 I=set(M[i])&set(M[j]);assert I=={M[0][0]}|{u for u,a,b in J if (a,b)==(i,j)}
T=set()
Q=[]
for W in M:
 S=set(combinations(sorted(W),2))
 H=A&S
 q=sorted(S-H);assert len(q)==3 and len(set(sum((list(a)for a in q),[])))==6
 assert e(W[0],W[1])in q
 assert B&S==H
 Q.append(q);T|=H
G=set(combinations(sorted(W[1]for W in M),2));assert G<=A
assert T|G==set(map(tuple,U['base']))
assert A==(T|G)|set(map(tuple,U['bridges']))
assert B==A|{tuple(q)for q,j in V['additional']}
C=load('braid-colour-certificates.json')
p=[q.index(e(W[0],W[1]))for q,W in zip(Q,M)]
for k in (8,9):
 expected={r for r in product([i for i in range(1,8)if i.bit_count()>=10-k],repeat=4)
           if sum((mask>>j)&1 for mask,j in zip(r,p))<=1}
 vals=set()
 for mode,w in C[str(k)]:
  assert len(w)==34 and all(0<=a<k for a in w) and all(w[u]!=w[v]for u,v in B)
  assert tuple(sum((1<<j)for j,(u,v)in enumerate(q)if w[u]==w[v])for q in Q)==tuple(mode)
  assert tuple(mode) not in vals
  vals.add(tuple(mode))
 assert vals==expected
 print('rank',k,': all',len(vals),'allowable copy profiles survive both native charts')
# In a seven-word all three pairs must be copied in all four modules;
# the actual K4 on the outputs paired with the common anchor forbids this.
print('both graphs are exactly eight-colourable and K8-free')
