"""Independent graph and word replay; all chromatic proofs are elementary."""
from itertools import combinations,product
from pathlib import Path
import json,networkx as nx
base=Path(__file__).resolve().parent
load=lambda f:json.loads((base/f).read_text())
def key(a,b):return tuple(sorted((a,b)))
def graph(V,E):
 G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(E);return G
def verify(D,n,m,k):
 E=set(map(tuple,D['edges']));P=list(map(lambda p:set(map(tuple,p)),D['pages']))
 w=D['word9']
 assert D['n']==n and len(E)==m and len(w)==n and all(0<=u<v<n for u,v in E)
 assert all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in E)
 assert not P[0]&P[1] and P[0]|P[1]==E
 for j,p in enumerate(P):
  assert nx.check_planarity(graph(range(n),p))[0]
  R=nx.PlanarEmbedding();R.set_data(dict(enumerate(D['rot'][j])));R.check_structure()
  assert {key(a,b)for a,b in R.edges}==p
 assert max(map(len,nx.find_cliques(graph(range(n),E))))==7
 return E,P
D=load('critical-donor-17.json');E,P=verify(D,17,82,9)
A=(0,1,2);L=tuple(range(3,10));R=tuple(range(10,17))
W=lambda U:set(combinations(A+U,2))-{(0,1),(1,2)}-{key(a,b)for a,b in zip(A,U)}
bridges=set(zip(L[:3],R[:3]))
assert E==W(L)|W(R)|bridges
rem=load('donor82-deletions.json');assert {tuple(q)for q,w in rem}==E and len(rem)==len(E)
for q,w in rem:
 assert len(w)==17 and all(0<=c<8 for c in w) and all(w[u]!=w[v]for u,v in E-{tuple(q)})
print('17/82: two compact modules, all 82 single-edge deletions have eight-words, planar split',list(map(len,P)))
X=load('equality-cable-17.json');F,Q=verify(X,17,81,8)
assert set(map(tuple,[X['missing_comparison']]))=={(4,11)} and F==E-{(4,11)} and X['forced_equal']==[1,4,11]
print('17/81: middle-anchor equality cable at eight, split',list(map(len,Q)))
X=load('quiet-nand-20.json');F,Q=verify(X,20,99,9)
T=set(X['guards']);assert T=={17,18,19} and not any(set(e)<=T for e in F)
assert {e for e in F if max(e)<17}==E
Y={a:[u for u,b in F if b==a]for a in T}
assert sorted(sum(Y.values(),[]))==list(range(17))
assert 19 not in {u for e in Q[1]for u in e}
seen=set()
for w in X['port_words']:
 assert len(w)==20 and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in F)
 eq=tuple(w[a]==w[b]for a,b in combinations(sorted(T),2));seen.add(eq)
assert seen=={(0,0,0),(0,0,1),(0,1,0),(1,0,0)}
print('20/99: exactly the four non-monochromatic guard partitions, split',list(map(len,Q)))
faces=[]
for j,p in enumerate(P):
 H=graph(range(17),p);assert nx.is_connected(H)
 B=nx.PlanarEmbedding();B.set_data(dict(enumerate(D['rot'][j])));S=set()
 F=[set(B.traverse_face(u,v,S))for u,v in B.edges if (u,v)not in S]
 faces.append({sum(1<<u for u in a|b)for a,b in product(F,repeat=2)})
assert max((a|b).bit_count()for a,b in product(*faces))==14
print('Fixed donor rotations: two guards can jointly meet at most 14 donor labels.')

X=load('quiet-equality-carrier-20.json');F,Q=verify(X,20,98,9)
Y=load('quiet-nand-20.json');assert F==set(map(tuple,Y['edges']))-{(4,11)}
assert X['forced_if_guards_equal']==[1,4,11] and X['guards']==[17,18,19]
w=X['word9'];assert len({w[u]for u in X['guards']})==1
assert len({w[u]for u in X['forced_if_guards_equal']})==1
w=X['word8'];assert len(w)==20 and all(0<=c<8 for c in w) and all(w[u]!=w[v]for u,v in F)
print('20/98: native ternary guarded equality at nine, split',list(map(len,Q)))
