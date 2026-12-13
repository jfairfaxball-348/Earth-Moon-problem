"""Replay native layers, the split-Hajós seed and the equality-delay insertions."""
from itertools import combinations
from pathlib import Path
from base64 import b85decode
from gzip import decompress
import json,sys
P=Path(__file__).resolve().parent
L=P.parent/'native-proxy-colour-languages'
if not L.exists():L=P.parent/'native_proxy_colour_languages_checkpoint'
sys.path.insert(0,str(L))
from controls import geom,word
from rotation import sheet
def e(u,v):return tuple(sorted((u,v)))
def K(V):return set(combinations(sorted(V),2))
def original(old):
 src=old['source'];E=geom(old);F=K(range(8))-{(0,1),(2,3)}
 assert len(E)==134 and old['n']==34 and len(src['wings'])==2
 for (u,v),o in zip(((0,1),(2,3)),src['wings']):
  J=o['labels'];W=(K(range(7))|K({0,*range(7,13)}))-{(0,1),(0,7)}
  W.add((1,7));assert W=={tuple(t)for t in o['wing_edges']}
  F|={e(J[a],J[b])for a,b in W}|{e(J[i],u if i in o['mount_to_first']else v)for i in range(13)}
 assert E==F
 word(old,E,8)
 return old
def check(d):
 old=d['source'];root=original(old)if old['n']==34 else check(old)
 d0=d['cell'];M={int(a):b for a,b in d['forward_map'].items()};p,q=d['entry'];a,b=d['exit'];k=d['moved_wing']
 H=K(range(2,9))-{(2,3)}|{(0,u)for u in d0['parts'][0]}|{(1,u)for u in d0['parts'][1]}
 assert set(d0['parts'][0]).isdisjoint(d0['parts'][1])and set(d0['parts'][0]+d0['parts'][1])==set(range(2,9))
 assert H==geom(d0) and len(H)==27
 assert [M[i]for i in (0,1,2,3)]==[p,q,a,b]
 S=set(root['source']['wings'][k]['labels']);assert set(d['tail_labels'])==S
 assert [p,q]==(list(((0,1),(2,3))[k]) if old['n']==34 else old['exit'])
 f=lambda t:a if t==p else b if t==q else t
 G=geom(d);word(d,G,8);Q=[{tuple(e)for e in p}for p in d['pages']]
 for i,(Z,W)in enumerate(zip(old['pages'],d0['pages'])):
  Z={tuple(e)for e in Z};W={tuple(e)for e in W}
  sheet(9,W|{(0,1),(2,3)},d0['seamed_rot'][i])
  assert Q[i]=={e(u,v)for u,v in Z if not {u,v}&S}|{e(f(u),f(v))for u,v in Z if {u,v}&S}|{e(M[u],M[v])for u,v in W}
 assert d['n']==old['n']+7 and len(G)==len(old['edges'])+27
 assert (p,q)not in G and (a,b)not in G
 print('Verified native extended rank-eight bank',d['n'],len(G))
 return root
if __name__=='__main__':check(json.loads(decompress(b85decode(''.join((P/'bank.b85').read_text().split())))))
