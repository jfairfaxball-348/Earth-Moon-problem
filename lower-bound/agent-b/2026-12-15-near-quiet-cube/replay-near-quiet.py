"""Recheck all literal near-quiet layouts and the cube Hall certificate."""
import json
from itertools import combinations
from pathlib import Path
import networkx as nx
root=Path(__file__).resolve().parent
def load(s):return json.loads((root/s).read_text())
def key(u,v):return tuple(sorted((u,v)))
def graph(n,es):
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(es);return G
def edges(D):
 E={tuple(e)for e in D['edges']}
 assert len(E)==len(D['edges']) and all(0<=u<v<D['n']for u,v in E)
 return E
def both(D):
 E=edges(D);n=D['n'];P=[set(map(tuple,p))for p in D['pages']]
 assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E
 for p,R in zip(P,D['rot'],strict=True):
  assert nx.check_planarity(graph(n,p))[0] and len(R)==n
  Z=nx.PlanarEmbedding();Z.set_data(dict(enumerate(R)));Z.check_structure()
  assert {key(u,v)for u,v in Z.edges}==p
 return list(map(len,P))
def module_body(D):
 A=D['anchors'];V=D['local'];N=D['n'];X=set(sum(A,[]));L=sum(V,[])
 assert sorted(list(X)+L)==list(range(N))
 for a,w in zip(A,V):assert len(set(a))==3 and len(w)==7
 S=[{key(u,v)for u,v in combinations(a+w,2)}-{key(x,y)for x,y in zip(a,w)}for a,w in zip(A,V)]
 Y={x:[]for x in X}
 for a,w in zip(A,V):
  for x,y in zip(a,w):Y[x].append(y)
 return S,Y
def control(f,m,n,t):
 D=load(f);E=edges(D);w=D['word9'];S,Y=module_body(D)
 compare={key(u,v)for W in Y.values()for u,v in combinations(W,2)}
 C=set(map(tuple,D['bridges']));B=set(D['modules_built']);assert len(B)==t
 assert C<=compare and E==set().union(*(S[i]for i in B))|C
 assert (D['n'],len(E))==(n,m) and len(w)==n and len(set(w))==8 and all(w[u]!=w[v]for u,v in E)
 live=set(sum([D['local'][i]for i in B],[]))
 assert any(set(k)<=live for k in C)
 # Seven forces all 3 pairs equal in each complete module; such a comparison refutes 7.
 print(f,'exact eight',both(D),'whole modules',t)
 return D
D=load('leaf-port-10.json');P=both(D)
E=edges(D);assert E==set(combinations(range(10),2))-{(0,1),(2,3),(4,5)}
for p,marked in zip(D['pages'],[[0,2,4],[1,2,4]]):
 assert nx.check_planarity(graph(11,list(map(tuple,p))+[(u,10)for u in marked]))[0]
assert [sum(u in e for e in D['pages'][1])for u in [0,1]]==[2,1]
assert all(D['word9'][u]!=D['word9'][v]for u,v in E)
print('near-quiet module:',P)
control('four-module-bank-33.json',169,33,4)
control('cube-partial-95.json',415,95,10)
D=load('cube-quiet-cycles-95.json');S,Y=module_body(D);E=edges(D)
B={key(u,v)for W in Y.values()for u,v in combinations(W,2)}
assert E==set.union(*S)|B and B==set(map(tuple,D['bridges']))
assert len(S)==12 and len(Y)==11 and (D['n'],len(E))==(95,538)
w=D['word10'];assert len(w)==95 and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
assert max(map(len,nx.find_cliques(graph(95,E))))==7
# In a nine-word each of 12 modules needs one copied hue; outputs
# for each of the 11 physical anchors form a clique. Impossible.
print('95/538 exact ten by Hall; no complete split claimed')
