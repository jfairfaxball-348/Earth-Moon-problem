from pathlib import Path
from itertools import product
import json,sys,networkx as nx
H=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
A=json.loads((Path(sys.argv[2]) if len(sys.argv)>2 else H.parent/'audit1450'/'graft-59.json').read_text())
M=json.loads((H/'words.json').read_text())
E0=set(map(tuple,A['edges']));P0=[set(map(tuple,p)) for p in A['pages']]
for name in ('path','claw'):
 D=json.loads((H/f'a-{name}.json').read_text());P=[set(map(tuple,p)) for p in D['pages']]
 E=P[0]|P[1];assert all(p<=q for p,q in zip(P0,P)) and not P[0]&P[1] and E==set(map(tuple,D['edges']))
 for p,R in zip(P,D['rot']):
  assert nx.check_planarity(nx.Graph(p))[0]
  b=nx.PlanarEmbedding();b.set_data(dict(enumerate(R)));b.check_structure()
  assert p=={tuple(sorted(e)) for e in b.edges}
 assert all(D['word9'][u]!=D['word9'][v] for u,v in E)
 Ext={e for e in E if e[0]>=59};assert len(Ext)==3 and nx.is_tree(nx.Graph(Ext))
 taps=[[u for u,j in E if j==i and u<59] for i in range(59,63)]
 assert all(len(taps[i-59])+sum(i in e for e in Ext)==9 for i in range(59,63))
 for key,w in ({'constructor':D['blocked_parent']}|M.get('translate' if name=='path' else name,{})).items():
  assert all(w[u]!=w[v] for u,v in E0)
  L=[set(range(9))-{w[i] for i in t} for t in taps]
  def lifts(F):return [q for q in product(*L) if all(q[i-59]!=q[j-59] for i,j in F)]
  assert not lifts(Ext)
  for e in Ext:
   x=lifts(Ext-{e});assert x
   z=w+list(x[0]);assert all(z[u]!=z[v] for u,v in E-{e})
  print(name,key,[sorted(a) for a in L],list(map(len,P)))
