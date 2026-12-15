"""Replay the two simultaneous port separations in a native gate."""
import json,sys
from itertools import combinations
import networkx as nx
D=json.load(open(sys.argv[1]));n=D['n'];E=set(map(tuple,D['edges']));P=[set(map(tuple,p))for p in D['pages']]
assert n==10 and len(E)==43 and not P[0]&P[1] and P[0]|P[1]==E and list(map(len,P))==[22,21]
assert set(combinations(range(10),2))-E==set(map(tuple,D['ports']))=={(0,1),(6,7)}
R=[]
for rot,p in zip(D['rot'],P):
 H=nx.PlanarEmbedding();H.set_data(dict(enumerate(rot)));H.check_structure()
 assert {tuple(sorted(e))for e in H.edges}==p
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(p);G.remove_nodes_from(D['common_guards']);R.append(G)
assert D['common_guards']==[2,3] and D['active_page']==0
assert all(not nx.has_path(R[0],u,v) and nx.has_path(R[1],u,v)for u,v in D['ports'])
assert {0,6} in [set(c)for c in nx.connected_components(R[0])]
w=D['word9'];assert len(w)==10 and max(w)<8 and all(w[a]!=w[b]for a,b in E)
print('Both ports break on the same saved page after deleting the two common guards.')
