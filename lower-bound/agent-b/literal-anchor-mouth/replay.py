"""Native shared three-anchor mouths and an exact shared outlet palette."""
from pathlib import Path
from itertools import combinations,product
from gzip import decompress
from base64 import b85decode
import json,sys
P=Path(__file__).resolve().parent
Q=P.parent/'native-proxy-colour-languages'
if not Q.exists():Q=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(Q))
from controls import geom,word
from rotation import edge,edges,sheet
def K(x):return set(combinations(sorted(x),2))
def load(k):return json.loads(decompress(b85decode(''.join((P/k).read_text().split()))))
def mouth(d):
 n=d['n'];H=set(d['socket']);R=K(H)|{edge(v,n)for v in H}
 assert len(H)==3 and len(d['face_witness'])==2
 Q=[edges(q,n)for q in d['pages']];assert not Q[0]&Q[1] and set.union(*Q)==edges(d['edge_set'],n)
 for i,T in enumerate(Q):
  sheet(n,T,d['rot'][i]);sheet(n+1,T|R,d['face_witness'][i])
 return set.union(*Q)
def old(H):
 E=mouth(H);A=set(range(5));B=set(range(5,12));F={e for e in E if set(e)<=B}
 assert H['n']==12 and len(E)==56 and set(H['socket'])<=A
 assert E==K(A)|set(product(A,B))|F
 assert all(any(w[u-5]==w[v-5]for u,v in F)for w in product(range(3),repeat=7))
 return E
def core(d):
 assert d['n']==8 and mouth(d)==K(range(8))
 return [edges(q,8)for q in d['pages']]
def wall(d):
 E=geom(d);word(d,E,9);B=core(d['core']);U=old(d['source']);O=set()
 for r,row in zip(d['coanchor'],d['maps']):
  M=dict(row);assert set(M)==set(range(12))and len(set(M.values()))==12
  assert list(M[u]for u in d['source']['socket'])==r
  assert set(M.values())&set(range(8))==set(r) and not ((set(M.values())-set(r))&O)
  O|=set(M.values())-set(r)
  for j,p in enumerate(d['source']['pages']):B[j]|={edge(M[u],M[v])for u,v in p}
 B[1]-=B[0];assert B==[edges(p,d['n'])for p in d['pages']] and d['n']==62 and len(E)==346
 print('Six native old donors, each with a literal named anchor triple',d['n'],len(E))
def arm(d,tile):
 n=d['n'];F=geom(d);word(d,F,9);H=d['source'];E=old(H);M=dict(d['tile_map']);a=d['old_hinge']
 assert set(M)==set(range(9))and len(set(M.values()))==9 and [M[j]for j in range(3)]==[a,12,13]
 assert len(d['guards'])==2 and {v for u,v in M.items()if u>=3 and v<12}==set(d['guards'])
 assert {edge(M[u],M[v])for u,v in tile}<=F
 for u,v in E:
  if a in (u,v):
   b=v if u==a else u;assert edge(a,b)in F or edge(12,b)in F
  else:assert (u,v)in F
 # At eight, the cut tile equates the split ends. The true old
 # rank-nine body is recovered in that colour, despite the aliases.
 assert all(13 not in e for e in d['pages'][d['quiet_page']])
 T=K(H['socket'])|{edge(u,n)for u in H['socket']}
 for j,q in enumerate(d['pages']):sheet(n,edges(q,n),d['rot'][j]);sheet(n+1,edges(q,n)|T,d['face_witness'][j])
def shared(d,tile):
 B=core(d['core']);q=d['outlet'];guards=set();F=geom(d);word(d,F,9)
 for a,row,sw in zip(d['arms'],d['maps'],d['swaps']):
  arm(a,tile);M=dict(row);assert set(M)==set(range(a['n']))and len(set(M.values()))==len(M) and M[13]==q
  guards|={M[v]for v in a['guards']}
  for j,p in enumerate(a['pages']):B[j^sw]|={edge(M[u],M[v])for u,v in p}
 assert d['arms'][0]['quiet_page']^d['swaps'][0]!=d['arms'][1]['quiet_page']^d['swaps'][1]
 B[1]-=B[0];assert B==[edges(g,d['n'])for g in d['pages']]
 assert guards==set(d['all_guards'])=={c for c in range(8)if c!=q and edge(c,q)in F}
 assert len(guards)==4 and d['n']==37 and len(F)==198
 assert set(map(int,d['outlet_words']))==set(range(9))-guards
 for k,w in d['outlet_words'].items():
  word({'n':37,'word9':w},F,9);assert w[:8]==list(range(8))and w[q]==int(k)
 print('Shared old outlet with four literal named guards',d['n'],len(F),'exact menu',sorted(map(int,d['outlet_words'])))
if __name__=='__main__':
 d=load('mouths.b85');wall(d['wall'])
 E=edges(d['cut']['edges'],9);assert E==K(range(9))-{(0,1)}
 shared(d['shared'],E)
