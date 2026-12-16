"""Check a genuine double donor and its explicit receiver-to-donor quotient."""
from pathlib import Path
import json
import networkx as nx
R=Path(__file__).resolve().parent
def load(f):return json.loads((R/f).read_text())
def E(d):return {tuple(e)for e in d['edges']}
def P(d):return [set(map(tuple,p))for p in d['pages']]
old=E(load('../2026-12-15-sparse-dual-receivers/sparse134-donor.json'))
A=load('wide-rank9-30-148.json')
B=load('wide-rank9-31-160.json')
iso={u:(29 if u==13 else u)for u in range(29)}
# Maximum clique twins 13-17; the replacement rank-nine copy uses site 29 as site 13.
mate={tuple(sorted((iso[u],iso[v])))for u,v in old}
assert len(mate)==len(old)==134 and mate<=E(A) and mate<=E(B)
for S,f,N,m,L in [(A,'wide-fold-29-140.json',29,140,[67,73]),(B,'wide-fold-30-152.json',30,152,[72,80])]:
 d=load(f);q=E(d);p=P(d)
 def image(u):return 13 if u==29 else u-int(u>29)
 def fold(T):return {tuple(sorted((image(u),image(v))))for u,v in T}
 assert d['fold']==[13,29] and d['n']==N and len(q)==m and q==fold(E(S))
 assert p[0]|p[1]==q and not p[0]&p[1] and list(map(len,p))==L
 assert all(p[j]<=fold(P(S)[j])for j in (0,1))
 delta={(1,13),(4,13),(13,22),(13,25),(13,26),(13,27)}
 assert {f for f in q if f[1]<29}==old|delta
 assert len(d['word9'])==N and all(d['word9'][u]!=d['word9'][v]for u,v in q)
 for f,rot in zip(p,d['rot']):
  g=nx.Graph(sorted(f));g.add_nodes_from(range(N));assert nx.check_planarity(g)[0]
  h=nx.PlanarEmbedding();h.set_data(dict(enumerate(rot)));h.check_structure()
  assert {tuple(sorted(e))for e in h.edges}==f
 assert all(len(z)<8 for z in nx.find_cliques(nx.Graph(sorted(q))))
 print(f'{N}/{m}: actual quotient, both labelled pages, original rank retained, proper nine-word')
print('Original and replacement 29-site rank-nine copies share 28 labels.')
A=load('wide-fold-30-152.json');D=load('wide-fold-30-160.json')
p=P(A);q=P(D);old=E(A);new=E(D)
added={tuple(e):j for e,j in D['added']}
assert len(added)==8 and new-old==added.keys() and old<=new
assert list(map(len,q))==[79,81]
assert all(q[j]==p[j]|{e for e,k in added.items()if j==k}for j in (0,1))
for p,r in zip(q,D['rot']):
 g=nx.Graph(sorted(p));g.add_nodes_from(range(30));assert nx.check_planarity(g)[0]
 h=nx.PlanarEmbedding();h.set_data(dict(enumerate(r)));h.check_structure()
 assert {tuple(sorted(e))for e in h.edges}==p
assert all(len(g)<8 for g in nx.find_cliques(nx.Graph(sorted(new))))
assert all(D['word9'][a]!=D['word9'][b]for a,b in new)
assert {tuple(e)for e,w in D['ablations']}==added.keys()
for e,w in D['ablations']:
 a,b=e;assert len(w)==30 and w[a]==w[b]
 assert all(w[u]!=w[v]for u,v in new-{tuple(e)})
print('30/160: eight actual comparisons; each one has an individual ablation witness.')
