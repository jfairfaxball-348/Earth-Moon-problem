"""Literal split, exact nine, edge criticality and pair flexibility."""
from itertools import combinations
import json,sys
import networkx as nx
A=json.load(open(sys.argv[1]))
B=json.load(open(sys.argv[2]))
E=set(map(tuple,B['edges']));P=[set(map(tuple,p))for p in B['pages']]
assert B['n']==19 and B['status']=='CONTROL' and len(E)==len(B['edges'])==96
assert list(map(len,P))==[47,49] and P[0]|P[1]==E and not P[0]&P[1]
for j,R in enumerate(B['rot']):
 H=nx.PlanarEmbedding();H.set_data(dict(enumerate(R)));H.check_structure()
 assert {tuple(sorted(e))for e in H.edges}==P[j]
C=[0,2,15,20,5];K=list(range(37,43));U=set(C+K)
F={tuple(sorted((a,b)))for a,b in zip(C,C[1:]+C[:1])}|set(combinations(K,2))|{(a,b)for a in C for b in K}
Q=[{e for e in map(tuple,p)if set(e)<=U} for p in A['pages']]
assert Q[0]|Q[1]==F
h,t=B['removed'];assert (h,t)==(40,39)
z=tuple(sorted((h,t)));ij,e=B['old_move'];e=tuple(e)
assert (ij,e)==(0,(37,40)) and e in Q[ij]
Q=[p-{z} for p in Q];Q[ij].remove(e);Q[1-ij].add(e)
M,N=[{int(v):i for v,i in m.items()}for m in B['maps']]
S={41,42,h}
assert set(B['shared'])==S and set(M)==set(N)==U
assert len(set(M.values()))==len(set(N.values()))==11
assert set(M.values())|set(N.values())==set(range(19))
assert set(M.values())&set(N.values())=={M[v]for v in S}
assert all(M[v]==N[v] for v in S)
bridge=tuple(sorted((M[t],N[t])));assert tuple(B['bridge'])==bridge
for j,p in enumerate(Q):
 G={tuple(sorted((m[u],m[v])))for m in (M,N) for u,v in p}
 assert P[j]==G|({bridge} if j==B['bridge_page'] else set())
# Removing the common K2 leaves exactly a Hajós join of two
# K4 join C5 factors along the checked guard edge, so a six-colour
# word would copy the hinge hue across both deleted edges, contrary
# to the retained bridge. The common K2 contributes two new hues.
J=nx.Graph();J.add_nodes_from(range(19));J.add_edges_from(E)
assert max(map(len,nx.find_cliques(J)))==7
def proper(w,k,C):
 assert len(w)==19 and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in C)
proper(B['word9'],9,E)
W=B['edge_deleted_word8'];assert len(W)==len(E)
for e,w in zip(sorted(E),W):proper(w,8,E-{e})
W=B['nonedge_menu9'];assert len(W)==23
for w in W:proper(w,9,E)
for u,v in set(combinations(range(19),2))-E:
 assert any(w[u]==w[v]for w in W) and any(w[u]!=w[v]for w in W)
print('19/96 [47+49], K8-free and nine-critical; 96 deletion words and all 75 nonedges flexible.')
