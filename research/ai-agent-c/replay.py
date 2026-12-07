"""Agent C exact 61/345 replay; Python 3 + NetworkX. No SAT required."""
import base64, gzip, hashlib, itertools, json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
packet=gzip.decompress(base64.b64decode((P/'packet.b64').read_text()))
assert hashlib.sha256(packet).hexdigest()=='f55fa88ceb4a36e1f19ab56a7fe16f3910d0fe9f148d23a3d673337a6c185c92'
x=json.loads(packet); cert=json.loads((P/'certificate.json').read_text())
V=set(range(61)); pages=[set(map(tuple,p)) for p in x['pages']]; missing=set(map(tuple,cert['missing'])); E=pages[0]|pages[1]|missing
assert x['n']==61 and [len(p) for p in x['pages']]==[170,166] and [len(p) for p in pages]==[170,166]
assert not pages[0]&pages[1] and not missing&(pages[0]|pages[1]) and len(missing)==9 and len(E)==345
assert all(u in V and v in V and u<v for u,v in E)
G=nx.Graph();G.add_nodes_from(V);G.add_edges_from(E)
rot=[]
for p in pages:
 H=nx.Graph();H.add_nodes_from(V);H.add_edges_from(p);ok,R=nx.check_planarity(H);assert ok;R.check_structure();rot.append(R.get_data())
 assert all(x['word'][u]!=x['word'][v] for u,v in p)
w=cert['ten_word'];assert len(w)==61 and set(w)==set(range(10)) and all(w[u]!=w[v] for u,v in E)
F=set(range(10)); pairs=[(0,8,2,6,44),(1,2,8,9,10),(3,9,5,7,27)]
assert {tuple(sorted(e)) for e in nx.non_edges(G.subgraph(F))}=={(a,b) for a,b,h,j,z in pairs}
for a,b,h,j,z in pairs:
 L={h}|set(range(z,z+10));R={h,j}|set(range(z+10,z+17));x0=z+1;y=z+10
 assert len(L)==11 and len(R)==9 and L&R=={h}
 assert {frozenset(e) for e in nx.non_edges(G.subgraph(R))}=={frozenset((h,y))}
 assert G.has_edge(x0,y) and not G.has_edge(h,x0)
 C={z,z+2,z+3,z+8,z+9};Q=L-C
 assert len(Q)==6 and len(C)==5
 assert {frozenset(e) for e in nx.non_edges(G.subgraph(L)) if frozenset(e)!=frozenset((h,x0))}=={frozenset(e) for e in nx.non_edges(G.subgraph(C))}
 assert nx.is_isomorphic(G.subgraph(C),nx.cycle_graph(5))
 assert all(G.has_edge(a,v) or G.has_edge(b,v) for v in L|R)
# K9-e forces h=y in eight colours; x0-y forces h!=x0.
# Restoring h-x0 in L gives K6 join C5, requiring nine colours.
# Each covered donor forces a!=b in nine colours, completing K10 on F.
rows=json.loads((P/'obstructions.json').read_text());assert len(rows)==18
for r in rows:
 p=r['page'];e=tuple(r['edge']);K=set(map(tuple,r['witness']));assert e in missing and e in K and K<=(pages[p]|{e})
 H=nx.Graph(K);assert not nx.check_planarity(H)[0]
 for u,v in K:
  H.remove_edge(u,v);assert nx.check_planarity(H)[0];H.add_edge(u,v)
cliques=[tuple(sorted(c)) for c in nx.find_cliques(G) if len(c)==8];covered=[];almost=[]
for a,b in nx.non_edges(G):
 for c in cliques:
  if a not in c and b not in c and set(c)<=set(G[a])|set(G[b]):covered.append((a,b,c))
 for c in nx.find_cliques(G.subgraph(set(G[a])&set(G[b]))):
  for Q in itertools.combinations(sorted(c),7):almost.append((a,b,Q))
assert len(covered)==108 and len(almost)==6
(P/'baseline.json').write_text(json.dumps(dict(n=61,edges=sorted(E),pages=[sorted(p) for p in pages],missing=sorted(missing))))
(P/'rotations.json').write_text(json.dumps(rot));(P/'separations.json').write_text(json.dumps(dict(covered=covered,almost=almost)))
(P/'graph.txt').write_text('61 345\n'+''.join(f'{u} {v} {0 if (u,v) in pages[0] else 1 if (u,v) in pages[1] else 2}\n' for u,v in sorted(E)))
print('PASS exact ten, 336/345 planar, 18 minimal obstructions, 108 covered K8 and 6 K9-e premises')
