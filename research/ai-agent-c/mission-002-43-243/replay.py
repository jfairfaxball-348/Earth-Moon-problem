import base64,gzip,json,hashlib,pathlib,itertools as it
import networkx as nx
packet=json.loads(gzip.decompress(base64.b64decode(pathlib.Path('packet.b64').read_text())))
hashes=['5d57222e855d0d94f83080cb41d2d896c101248df84064d2bde40eebfcaa146c','5dcb9f05795378aa2d40419d5ee10dd211bd3b646ffcf19af359c61cd0f013e7']
def graph(es):
 g=nx.Graph();g.add_nodes_from(range(43));g.add_edges_from(es);return g
def canon(es):return sorted(tuple(sorted(e)) for e in es)
for k,v in enumerate(packet['compact_guard_variants']):
 d=json.load(open(f'variant{k}.json'));E,A,B=map(canon,(d['edges'],*d['pages']))
 assert d['n']==v['n']==43 and E==canon(v['edges']) and [A,B]==[canon(p) for p in v['pages']]
 assert d['ten']==v['ten'] and d['nine']==v['nine']
 assert len(E)==len(set(E))==243 and len(A)==len(set(A))==118 and len(B)==len(set(B))==117
 assert all(0<=u<w<43 for u,w in E)
 assert hashlib.sha256(json.dumps(E,separators=(',',':')).encode()).hexdigest()==hashes[k]==d['hash']
 E,A,B=map(set,(E,A,B));assert A.isdisjoint(B) and A|B<=E
 ten,nine=d['ten'],d['nine'];assert len(ten)==len(nine)==43 and set(ten)<=set(range(10)) and set(nine)<=set(range(9))
 assert all(ten[u]!=ten[w] for u,w in E) and all(nine[u]!=nine[w] for u,w in A|B)
 M=sorted(E-A-B);assert M==canon(d['missing'])==canon(v['missing'])
 rotations=[];obs=[]
 for p,P in enumerate((A,B)):
  ok,emb=nx.check_planarity(graph(P));assert ok;emb.check_structure()
  rotations.append({str(w):list(emb.neighbors_cw_order(w)) for w in emb})
  for e in M:
   ok,K=nx.check_planarity(graph(P|{e}),counterexample=True);assert not ok
   obs.append(dict(edge=e,page=p,kuratowski=canon(K.edges())))
 pathlib.Path(f'rotation{k}.json').write_text(json.dumps(rotations))
 pathlib.Path(f'obstructions{k}.json').write_text(json.dumps(obs))
 print(k,hashes[k],len(A),len(B),M)
 if k==1:
  X=set(range(15));Y=set(range(14,43));h=14;S={2,7,13};T={17,20};G=graph(E)
  assert X&Y=={h} and X|Y==set(G)
  assert G.subgraph(X).number_of_edges()==76 and G.subgraph(Y).number_of_edges()==161
  assert {(u,w) for u in X-Y for w in Y-X if G.has_edge(u,w)}==set(it.product(S,T))
  assert not any(G.has_edge(h,w) for w in S|T)
  EX={e for e in E if set(e)<=X};EY={e for e in E if set(e)<=Y}
  assert len(EX)==76 and len(EY)==161 and EX.isdisjoint(EY) and E-EX-EY==set(it.product(S,T))
  def parts(n,lo=1):
   if n==0:yield ();return
   for i in range(lo,n+1):
    for q in parts(n-i,i):yield (i,)+q
  profiles=[q for q in parts(14) if len(q)>1 and sum(1 if c==1 else 3*c-3 for c in q)>=37]
  assert profiles==[(1,13)]
  print('Variant 1 face-capacity premises verified; see README for theorem.')
