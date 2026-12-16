"""Check the actual two-triangle bridge and its isolated colour effect."""
import json
from itertools import product
from pathlib import Path
import networkx as nx
R=Path(__file__).resolve().parent
def load(name):return json.loads((R/name).read_text())
base=load('rank9-triangle-32-164.json')
d=load('rank9-linked-triangles-35-188.json')
def es(q):return set(map(tuple,q))
P=[es(p)for p in d['pages']]
E=es(d['edges'])
assert d['n']==35 and len(E)==188 and P[0]|P[1]==E and not P[0]&P[1]
assert [len(p)for p in P]==[94,94]
assert [{e for e in p if e[1]<32}for p in P]==[es(p)for p in base['pages']]
for p,r in zip(P,d['rot']):
    H=nx.PlanarEmbedding();H.set_data(dict(enumerate(r)));H.check_structure()
    assert {tuple(sorted(e))for e in H.edges}==p
    G=nx.Graph();G.add_nodes_from(range(35));G.add_edges_from(p)
    assert nx.check_planarity(G)[0]
assert all(len(c)<8 for c in nx.find_cliques(nx.Graph(sorted(E))))
def proper(w,F):
    return all(0<=v<9 for v in w)and all(w[u]!=w[v]for u,v in F)
assert len(d['word9'])==35 and proper(d['word9'],E)
assert {e for e in E if 29<=e[0]<32<=e[1]}=={(31,32)}
T={e for e in E if e[0]>=29 and not(29<=e[0]<32<=e[1])}
assert T=={(29,30),(29,31),(30,31),(32,33),(32,34),(33,34)}
w=d['bridge_blocked_word9']; assert len(w)==29 and proper(w,{e for e in E if e[1]<29})
neighbors={j:{u for u,v in E if u<29 and v==j}for j in range(29,35)}
lists={j:set(range(9))-{w[u]for u in N}for j,N in neighbors.items()}
A=[p for p in product(*(lists[j]for j in range(29,32)))if len(set(p))==3]
B=[p for p in product(*(lists[j]for j in range(32,35)))if len(set(p))==3]
assert A and B and {p[-1]for p in A}=={p[0]for p in B}=={d['bridge_hue']}=={7}
w=d['list_blocked'];assert len(w)==32 and proper(w,es(base['edges']))
assert [set(range(9))-{w[u]for u,v in E if u<32 and v==j}for j in range(32,35)]==[{0,3}]*3
print('35/188: two checked 94-edge pages; both triangles separately extend an old donor word but the actual bridge forbids their combination.')
