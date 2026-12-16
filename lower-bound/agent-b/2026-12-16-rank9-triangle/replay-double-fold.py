"""Replay the actual preserved-rank double role quotient and the strict colour cut."""
from itertools import product
from pathlib import Path
import json
import networkx as nx
R=Path(__file__).resolve().parent
def load(n):return json.loads((R/n).read_text())
def edges(d):return set(map(tuple,d['edges']))
def pages(d):return [set(map(tuple,p))for p in d['pages']]
def quotient(F,a,b):
    return {tuple(sorted((a if x==b else x,a if y==b else y)))for x,y in F}
A=load('rank9-linked-triangles-35-188.json')
d=load('rank9-double-fold-33-176.json')
D=edges(A);E=edges(d);P=pages(d);Q=pages(A)
assert d['source_size']==[34,182] and d['fold']==[14,32] and d['transfer'] is None
# First A's 34->16, then our 32->14; final old 33 is relabelled 32.
mid=lambda F:quotient(F,16,34)
def finish(F):
    return {tuple(v-1 if v>32 else v for v in f)for f in quotient(mid(F),14,32)}
assert len(mid(D))==182 and E==finish(D) and len(E)==176
assert P[0]|P[1]==E and not P[0]&P[1] and list(map(len,P))==[87,89]
core=lambda F:{e for e in F if e[1]<29}
old=core(D)
assert len(old)==134 and core(E)==old|{(5,16),(1,14)}
assert all(P[j]<=finish(Q[j]) for j in (0,1))
assert core(Q[0])-P[0]=={(2,14),(14,15)} and not (core(Q[1])-P[1])
assert {(2,14),(14,15)}<=P[1]
for p,r in zip(P,d['rot']):
    G=nx.Graph();G.add_nodes_from(range(33));G.add_edges_from(p)
    assert nx.check_planarity(G)[0]
    H=nx.PlanarEmbedding();H.set_data(dict(enumerate(r)));H.check_structure()
    assert {tuple(sorted(f))for f in H.edges}==p
assert all(len(k)<8 for k in nx.find_cliques(nx.Graph(sorted(E))))
assert len(d['word9'])==33 and all(d['word9'][u]!=d['word9'][v]for u,v in E)
def lists(N,F,w):
    return [set(range(9))-{w[a]for a,b in F if a<29 and b==v}for v in range(29,N)]
def extensions(N,F,w):
    assert all(w[a]!=w[b]for a,b in core(F))
    S=lists(N,F,w)
    return sum(all(z[u-29]!=z[v-29]for u,v in F if u>=29)for z in product(*S))
w=d['blocked'][0]
assert len(w)==29 and all(w[u]!=w[v]for u,v in core(E))
assert extensions(34,mid(D),w)>0 and extensions(33,E,w)==0
assert lists(34,mid(D),w)[-1]=={1} and w[14]==1 and not lists(33,E,w)[-1]
print('33/176: exact 87+89 split and literal word survives initial fold, but the second causes a palette-empty site on the same donor word.')
