import json,itertools as it,sys
from pathlib import Path
import networkx as nx
H=Path(sys.argv[1])
A,C,X,L=(json.loads((H/f).read_text()) for f in ('a61.json','a63.json','witnesses.json','word.json'))
P,B=(json.loads((Path(sys.argv[2])/f).read_text()) for f in ('graft-59.json','dual-receiver-native.json'))
def pages(d):
 p=[{tuple(e) for e in P} for P in d['pages']]
 assert p[0]|p[1]=={tuple(e) for e in d['edges']} and not p[0]&p[1]
 for q,r in zip(p,d['rot']):
  G=nx.Graph(q);assert nx.check_planarity(G)[0]
  k=nx.PlanarEmbedding();k.set_data(dict(enumerate(r)));k.check_structure()
  assert {tuple(sorted(e)) for e in k.edges()}==q
 assert all(d['word9'][i]!=d['word9'][j] for i,j in p[0]|p[1])
 return p
P0,P1,P2,PB=map(pages,(P,A,C,B))
assert all(p<=q<=r for p,q,r in zip(P0,P1,P2))
for m,(d,old) in enumerate(((A,P1),(C,P2))):
 off=59+2*m
 assert {e for p in old for e in p if e[1]>=off}=={(i,off+j) for j,t in enumerate(d['taps']) for i in t}|{(off,off+1)}
hw=[None]*2
for x in X:
 p,e=x['page'],tuple(x['edge']);F={tuple(q) for q in x['witness']}
 assert F<=P2[p]|{e} and e in F and not nx.check_planarity(nx.Graph(F))[0]
assert {(x['page'],tuple(x['edge'])) for x in X}==set(it.product((0,1),it.product((59,60),(61,62))))
def rejects(w,rows):
 return len({w[i] for i in rows[0]})==8 and {w[i] for i in rows[0]}=={w[i] for i in rows[1]}
words=[C['word9'][:59],A['blocked_parent'],C['blocked_parent'][:59],L,B['reference']]
seen=[]
for w in words:
 assert all(w[i]!=w[j] for i,j in P0[0]|P0[1])
 seen.append(tuple(rejects(w,r) for r in (A['taps'],C['taps'],B['rows'])))
assert {x[:2] for x in seen}==set(it.product((False,True),repeat=2))
print('A four-outcome witnesses and B own witness compared:',seen)
for i,d in enumerate((A,C)):
 merged=[p|{(u+(4 if u>=59 else 0),v+(4 if v>=59 else 0)) for u,v in q} for p,q in zip((P1,P2)[i],PB)]
 print('direct common mount A',d['n'],[nx.check_planarity(nx.Graph(p))[0] for p in merged])
