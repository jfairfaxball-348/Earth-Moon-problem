"""Verify actual pages and literal Hall failures over the genuine rank-nine body."""
import json
from itertools import combinations,product
from pathlib import Path
from runpy import run_path
import networkx as nx
R=Path(__file__).resolve().parent
n=29
E0=run_path(str(R.parent/'2026-12-15-sparse-dual-receivers'/'replay-sparse134.py'))['donor']()
assert len(E0)==134
def load(name):return json.loads((R/name).read_text())
def edges(rows):return set(map(tuple,rows))
tri=set(combinations(range(29,32),2))
def proper(w,E):
    return all(0<=v<9 for v in w)and all(w[u]!=w[v]for u,v in E)
def lists(E,w):
    return [set(range(9))-{w[u]for u,v in E if u<29 and v==j}for j in range(29,32)]
def extends(L,F=tri):
    return any(all(w[u-29]!=w[v-29]for u,v in F)for w in product(*L))
def geometry(d,m,sz):
    E=edges(d['edges']);P=[edges(q)for q in d['pages']]
    assert d['n']==32 and len(E)==m and P[0]|P[1]==E and not P[0]&P[1]
    assert list(map(len,P))==sz and proper(d['word9'],E) and len(d['word9'])==32
    assert {e for e in E if e[1]<29}==E0 and {e for e in E if e[0]>=29}==tri
    for p,r in zip(P,d['rot']):
        H=nx.PlanarEmbedding();H.set_data(dict(enumerate(r)));H.check_structure()
        assert {tuple(sorted(e))for e in H.edges}==p
        G=nx.Graph();G.add_nodes_from(range(32));G.add_edges_from(p)
        assert nx.check_planarity(G)[0]
    G=nx.Graph(sorted(E));assert all(len(k)<8 for k in nx.find_cliques(G))
    return E,P
A=load('rank9-triangle-32-158.json');E,P=geometry(A,158,[78,80])
w=A['list_blocked'];assert proper(w,E0)and len(w)==29
assert lists(E,w)==[{3,4}]*3 and not extends(lists(E,w))
assert all(extends(lists(E,w),tri-{f})for f in tri)
B=load('rank9-triangle-32-164.json');E1,Q=geometry(B,164,[83,81])
S={tuple(e):j for e,j in B['added']};assert len(S)==6 and not E&S.keys()
assert E1==E|S.keys() and all(Q[j]==P[j]|{e for e,i in S.items()if i==j}for j in (0,1))
assert len({tuple(w)for w in B['new_blocked']})==10
for w in B['new_blocked']:
    assert proper(w,E0)and len(w)==29 and extends(lists(E,w))and not extends(lists(E1,w))
w=B['new_blocked'][-1]
assert lists(E1,w)==[{7},{5,7},{5,7}] and all(extends(lists(E1,w),tri-{f})for f in tri)
print('32/158 and 32/164: genuine rank-nine old body, checked planar pages, nine-words, and eleven literal excluded donor words.')
