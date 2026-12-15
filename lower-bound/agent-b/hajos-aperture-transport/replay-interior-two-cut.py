"""Verify the four-contact quiet wire with its interior two-site separator."""
import json,sys
from itertools import combinations
import networkx as nx
D=json.load(open(sys.argv[1]));n=D['n'];E=set(map(tuple,D['edges']));P=[set(map(tuple,p))for p in D['pages']]
assert n==13 and len(E)==61 and not P[0]&P[1] and P[0]|P[1]==E and list(map(len,P))==[31,30]
G=[]
for R,p in zip(D['rot'],P):
 h=nx.PlanarEmbedding();h.set_data(dict(enumerate(R)));h.check_structure();assert {tuple(sorted(e))for e in h.edges}==p
 g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(p);G.append(g)
u,v=D['ports'];assert (u,v)==(12,1)
B=set(range(n))-{u,v};q=nx.Graph();q.add_nodes_from(B);q.add_edges_from(e for e in E if set(e)<=B)
f=nx.complement(q);C={a for a,k in f.degree()if k}
assert len(C)==5 and f.number_of_edges()==5 and nx.is_connected(f.subgraph(C)) and all(f.degree(a)==2 for a in C)
assert all(sum(tuple(sorted((a,w)))in E for w in (u,v))==1 for a in B)
assert set(G[0][u])=={0,2,4,10} and not G[1][u] and nx.node_connectivity(G[0],u,v)==2
assert [S for S in combinations(sorted(B),2)if not nx.has_path(G[0].subgraph(set(range(n))-set(S)),u,v)]==[(6,11)]
assert not set(G[0][u])&{6,11}
w=D['word9'];assert len(w)==n and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in E)
print('Four-contact native inequality; unique interior two-site separator (6,11), quiet site isolated.')
