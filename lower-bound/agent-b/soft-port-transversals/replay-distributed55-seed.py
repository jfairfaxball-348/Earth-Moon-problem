"""Check the six-module, five-comparison partial split; not a full witness."""
import json
import networkx as nx
D=json.load(open('distributed-55.json'))
S=json.load(open('distributed-native-seed-55.json'))
E=set(map(tuple,D['edges']))
P=[set(map(tuple,p))for p in S['pages']];F=set.union(*P)
assert S['n']==55 and set(map(tuple,S['edges']))==E and len(E)==305
assert not P[0]&P[1] and F<E and len(F)==247 and list(map(len,P))==[116,131]
assert set(map(tuple,S['missing']))==E-F
for p,R in zip(P,S['rot']):
 G=nx.PlanarEmbedding();G.set_data(dict(enumerate(R)));G.check_structure()
 assert {tuple(sorted(e))for e in G.edges}==p
K={i for i,_,_ in S['layers_built']}
assert len(K)==6
from itertools import combinations
for i in K:
 U=sorted(D['anchors'][i]+D['local'][i])
 assert {e for e in combinations(U,2)if e in E}<=F
J=set(map(tuple,S['placed_bridges']))
assert len(J)==5 and F&set(map(tuple,D['bridges']))==J
print('Six complete modules + five comparisons; literal split of 247 drawn edges, 58 edges unplaced.')
