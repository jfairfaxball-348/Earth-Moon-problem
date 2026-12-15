"""Literal compact chromatic quotient targets; no planarity asserted."""
import json,sys
from pathlib import Path
from itertools import combinations
from importlib import import_module
rec_words=import_module('check-quiet-hybrid82').rec_words
base=Path(__file__).resolve().parent
Q=json.loads((base/'quiet-dual-quotient-atlas.json').read_text())
D=json.loads((base/'critical-donor-17.json').read_text())
E=set(map(tuple,D['edges']))
def norm_edge(u,v):return tuple(sorted((u,v)))
def clique(W,V):return set(combinations(sorted(V),2))<=W
K=json.loads((base/'quiet-quotient-link-certs.json').read_text())
for i,q in enumerate(Q):
 W={(u,(17 if v==18 else 18) if v>=17 else v)for u,v in map(tuple,q)}
 assert len(W)==102 and max(v for u,v in W)==18 and {e for e in W if e[1]<17}==E
 assert set(u for u,v in W if v>=17)==set(range(17))
 N=[{v-17 for x,v in W if x==u and v>=17}for u in range(17)]
 assert all(N)
 cliques=[{u for u in range(17) if j not in N[u]}for j in (0,1)]
 assert all(len(A)==7 and set(combinations(sorted(A),2))<=E for A in cliques)
 no9,states=rec_words(sorted(E),N,[0,1])
 assert not no9
 w=D['word9']+[9,9]
 assert all(w[u]!=w[v]for u,v in W)
 print('quotient',i,'exact ten',len(W),'edges, distinct-hue search',states,'states')
 data=K[i];root=data['root'];S=set(data['side'])
 assert len(S)==8 and root not in S and clique(W,S)
 missing={u for u in S if norm_edge(u,root) not in W}
 assert missing==set(data['missing']) and missing==set(map(int,data['branches']))
 for c,raw in data['branches'].items():
  c=int(c);X=set(raw)
  assert len(X)==8 and not X&(S|{root}) and clique(W,X)
  assert all(norm_edge(u,root)in W or norm_edge(u,c)in W for u in X)
 print('quotient',i,'link obstruction replayed')
 if '--emit' in sys.argv:
  p=Path(f'quiet-quotient-{i}-not-biplanar.json')
  p.write_text(json.dumps(dict(n=19,edges=sorted(W),word10=w,status='NOT-BIPLANAR',link=data),separators=(',',':'))+'\n')
