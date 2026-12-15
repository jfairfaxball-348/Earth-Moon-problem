"""Verify the true private folds, two resulting pages, and the literal preserved interface words."""
import gzip,json
from pathlib import Path
import networkx as nx
from importlib import import_module
K=import_module('replay-sparse134')
source=K.load('double-cover134-best.json');d=K.load('private-fold-double-cover134-best-control.json')
F=K.donor();K.geometry(F)
ops=d['private_folds'];drop={g for g,u in ops}
assert ops==[[31,7],[30,15]] and len(drop)==2
P=[K.E(q)for q in d['pages']];Q=[K.E(q)for q in source['pages']]
M={u:i for i,u in enumerate(v for v in range(37)if v not in drop)}
for g,u in ops:M[g]=M[u]
assert all(K.e(g,u)not in Q[0]|Q[1]for g,u in ops)
S=[{K.e(M[u],M[v])for u,v in q}for q in Q]
assert all(u<v for q in S for u,v in q)
assert not P[0]&P[1] and P[0]|P[1]==S[0]|S[1] and all(p<=q for p,q in zip(P,S))
G=K.E(d['edges']);assert G==P[0]|P[1] and d['n']==35 and len(G)==180 and tuple(map(len,P))==(88,92)
B={e for e in G if e[1]<29};assert F<=B and B-F=={(0,15),(7,15),(7,16)}
for j,p in enumerate(P):
 R=nx.PlanarEmbedding();R.set_data(dict(enumerate(d['rot'][j])));R.check_structure()
 assert {K.e(u,v)for u,v in R.edges}==p
 H=nx.Graph(sorted(p));H.add_nodes_from(range(35));assert nx.check_planarity(H)[0]
assert K.proper(d['word9'],G,9) and len(d['word9'])==35
assert max(map(len,nx.find_cliques(nx.Graph(sorted(G)))))==7
with gzip.open(Path(__file__).with_name('private-fold134-projections.json.gz'),'rt')as f:
 words=json.load(f)
A0,T=words['ports'];assert T==[M[u]for u in A0]
L0=words['old_words'];L=words['new_words'];assert len(L)==196 and set(L)==set(L0)
E=K.E(source['edges'])
for s,w in L.items():
 v=L0[s]
 assert len(w)==35 and K.proper(w,G,9) and s==''.join(str(w[u])for u in T)
 assert len(v)==37 and K.proper(v,E,9) and s==''.join(str(v[u])for u in A0)
print('35/180 native, exact nine via retained donor; 196 literal live six-port patterns retained')
