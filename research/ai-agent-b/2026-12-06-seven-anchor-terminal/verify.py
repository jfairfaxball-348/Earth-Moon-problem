"""Independent rotation, literal domain and nine-core verifier."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def pages(z):
 P=[];n=z['n']
 for j in (1,2):
  W=list(map(tuple,z[f'edges_part{j}']));assert len(W)==len(set(W)) and all(0<=u<v<n for u,v in W)
  G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W)
  s,R=nx.check_planarity(G);assert s;R.check_structure();P.append(set(W))
 assert not P[0]&P[1];return P
def proper(z,E,c):
 return len(c)==z['n']and all(h in range(9)for h in c)and all(c[u]!=c[v]for u,v in E)
a=json.loads((D/'anchor-parent.json').read_text());z=json.loads((D/'control.json').read_text());P=pages(a);Q=pages(z);F=P[0]|P[1];E=Q[0]|Q[1]
B=z['anchor_roles'];t=z['n']-1;assert B==a['anchor_roles'] and t==a['n']
required=set(itertools.combinations(sorted(B),2));assert required<=E and required<=F
e=lambda u,v:tuple(sorted((u,v)))
assert max(sum(e(u,v)in F for v in B)for u in range(t)if u not in B)==4
neighbors={v for v in B if e(v,t)in E};assert len(neighbors)==7
assert neighbors==set(z['routing'][0]['chosen_anchors'])
W={i for i,u in enumerate(B)if u not in neighbors}|{8}
assert set(map(int,z['pinned_colourings']))==W
for q,C in z['pinned_colourings'].items():
 assert proper(z,E,C)and C[t]==int(q)and [C[u]for u in B]==list(range(8))
G=nx.Graph();G.add_nodes_from(range(t+1));G.add_edges_from(E)
J=nx.k_core(G,k=9);V=set(J);assert sorted(V)==z['induced_core']and set(B+[t])<=V
assert proper(a,F,a['colouring9'])and proper(z,E,z['colouring9'])
print('Verified real two-page graph, kept core, and exact terminal hues:',len(E),len(J),sorted(W))
