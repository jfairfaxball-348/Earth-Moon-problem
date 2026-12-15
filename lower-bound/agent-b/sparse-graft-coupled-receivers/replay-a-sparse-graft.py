from itertools import combinations,pairwise
from pathlib import Path
import json
import networkx as nx
import sys
H=Path(sys.argv[1])
derive,a,b=(json.loads((H/name).read_text()) for name in ('donor-derivation.json','full-graft.json','graft-59.json'))
def graph(d):
 G=nx.Graph();G.add_nodes_from(range(d['n']));G.add_edges_from(d['edges'])
 assert G.number_of_edges()==len(d['edges'])
 for P,R in zip(d['pages'],d['rot']):
  q=nx.Graph(P);assert nx.check_planarity(q)[0]
  em=nx.PlanarEmbedding();em.set_data(dict(enumerate(R)));em.check_structure()
  assert set(map(frozenset,em.edges))==set(map(frozenset,P))
 assert len(d['edges'])==sum(map(len,d['pages'])) and set(map(frozenset,d['edges']))=={frozenset(e) for p in d['pages'] for e in p}
 assert all(d['word9'][i]!=d['word9'][j] and 0<=d['word9'][i]<9 and 0<=d['word9'][j]<9 for i,j in G.edges)
 return G
G,T=graph(a),graph(b)
def make_factor(m):
 cycle=[m[i] for i in (3,8,4,9,10)];clique=set(m)-set(cycle)
 q=nx.Graph();q.add_edges_from(combinations(clique,2));q.add_edges_from((u,v) for u in clique for v in cycle);q.add_edges_from(pairwise(cycle+[cycle[0]]))
 assert nx.graph_clique_number(q)==8 if hasattr(nx,'graph_clique_number') else max(map(len,nx.find_cliques(q)))==8
 return q
def chain(factors):
 g=make_factor(factors[0][0])
 for (prev,_,cut),(vertices,entry,_) in pairwise(factors):
  q=make_factor(vertices);gone={prev[i] for i in cut};other={vertices[i] for i in entry}
  assert set(g)&set(q)==gone&other and len(gone&other)==1
  g.remove_edge(*gone);q.remove_edge(*other);g=nx.compose(g,q);g.add_edge(*(gone^other))
 assert g.number_of_edges()==197 and len(g)==41
 return g
L=nx.relabel_nodes(chain(derive['left']),dict(enumerate(derive['left_image'])));R=chain(derive['right'])
assert not list(nx.selfloop_edges(L))
x=a['left_drop'];y=a['right_drop'];M=dict(a['map'])
L.remove_edge(*x);R.remove_edge(*y)
for (q,w) in [(L,a['left_deleted8']),(R,a['right_deleted8'])]:
 assert all(w[i]!=w[j] and max(w[i],w[j])<8 for i,j in q.edges)
R=nx.relabel_nodes(R,M);s=set(L)&set(R)
assert len(s)==3 and all(L.has_edge(i,j) and R.has_edge(i,j) for i,j in combinations(s,2))
y=[M[v] for v in y];assert len(set(x)&set(y))==1 and set(x)&set(y)<=s and set(x)^set(y)==set(a['bridge'])
H0=nx.compose(L,R);H0.add_edge(*a['bridge'])
assert H0.number_of_edges()==369 and set(map(frozenset,H0.edges))<=set(map(frozenset,G.edges))
order=[]
for u in b['peel']:
 order.append(H0.degree(u)); assert order[-1]<=7;H0.remove_node(u)
assert list(sorted(H0))==b['old_labels']
g=nx.convert_node_labels_to_integers(H0,ordering='sorted')
assert set(map(frozenset,g.edges))==set(map(frozenset,T.edges))
assert min(dict(T.degree()).values())==8 and max(map(len,nx.find_cliques(T)))==7
for e,w in b['four_deletion_lifts']:
 F=T.copy();F.remove_edge(*e);assert all(w[i]!=w[j] and max(w[i],w[j])<8 for i,j in F.edges)
print('independent: full',G.number_of_nodes(),G.number_of_edges(),'pruned',len(T),T.number_of_edges(),'peel degrees',order,'exact9 by two chains')
