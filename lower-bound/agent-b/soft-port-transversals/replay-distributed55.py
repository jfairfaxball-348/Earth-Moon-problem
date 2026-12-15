import json
from itertools import product
import networkx as nx
D=json.load(open('distributed-55.json'));R=json.load(open('distributed-interface-55.json'))
E=set(map(tuple,D['edges'])); assert D['n']==55 and len(E)==305
W=D['word10']; assert len(W)==55 and set(W)==set(range(10)) and all(W[u]!=W[v]for u,v in E)
A=D['anchors'];J=D['comparisons']
assert all(A[i][p]==A[j][p]for i,j,p in J)
assert all(any(z[i]==z[j]==p for i,j,p in J)for z in product(range(3),repeat=7))
G=nx.Graph();G.add_nodes_from(range(55));G.add_edges_from(E)
assert max(map(len,nx.find_cliques(G)))==7
M=dict(R['map']);I={tuple(sorted((M[u],M[v])))for u,v in E if u in M and v in M}
P=[set(map(tuple,p))for p in R['pages']]
assert len(M)==27 and len(I)==95 and P[0]|P[1]==I and not P[0]&P[1] and list(map(len,P))==[60,35]
for q,rot in zip(P,R['rot']):
 b=nx.PlanarEmbedding();b.set_data(dict(enumerate(rot)));b.check_structure()
 assert {tuple(sorted(e))for e in b.edges}==q
H=json.load(open('trim-soft-52.json'));F=set(map(tuple,H['edges']))
S=json.load(open('trim299-single-edge-words.json'))
assert len(F)==len(S)==299
for x,w in zip(sorted(F),S):assert len(w)==52 and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in F-{x})
print('Verified distributed 55/305 colour obstruction, only 27/95 interface placed; checked 299 deletion words for the separate closed graph.')
