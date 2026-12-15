"""Replay the degree-two split-apex inequality wire."""
import json,sys
from itertools import combinations
import networkx as nx
D=json.load(open(sys.argv[1]));E=set(map(tuple,D['edges']));P=[set(map(tuple,p))for p in D['pages']]
assert D['n']==13 and len(E)==61 and len(D['edges'])==61 and P[0]|P[1]==E and not P[0]&P[1]
G=[]
for R,p in zip(D['rot'],P):
 h=nx.PlanarEmbedding();h.set_data(dict(enumerate(R)));h.check_structure()
 assert {tuple(sorted(e)) for e in h.edges}==p
 g=nx.Graph();g.add_nodes_from(range(13));g.add_edges_from(p);G.append(g)
u,v=D['ports'];S=set(D['separator']);p=D['active_page'];B=set(D['body'])
assert set(range(13))==B|{u,v} and len(B)==11
J=nx.Graph();J.add_nodes_from(B);J.add_edges_from([e for e in E if set(e)<=B])
F=nx.complement(J);C={x for x,k in F.degree()if k}
assert len(C)==5 and F.number_of_edges()==5 and nx.is_connected(F.subgraph(C)) and all(F.degree(x)==2 for x in C)
def e(a,b):return tuple(sorted((a,b)))
assert e(u,v)not in E and len(S)==2 and e(*S) in E
assert all((e(u,x)in E)+(e(v,x)in E)==1 for x in B)
assert set(G[p][u])==S and not G[1-p][u]
assert nx.node_connectivity(G[p],u,v)==2
cuts=[set(T) for T in combinations(sorted(B),2) if not nx.has_path(G[p].subgraph(set(range(13))-set(T)),u,v)]
assert cuts==[S] # unique minimum separator in this saved drawing
w=D['word9'];assert len(w)==13 and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in E)
# Equal port hues would leave only eight hues for K6 joined to C5.
print('13/61; two-site active separator; quiet terminal isolated; independent ports unequal in every nine-word.')
