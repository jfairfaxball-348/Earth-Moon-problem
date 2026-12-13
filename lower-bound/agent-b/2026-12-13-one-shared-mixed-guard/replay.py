"""Replay the physically native mixed delay with one actual separating guard."""
from pathlib import Path
from itertools import combinations
import json
from rotcheck import e,planar_rotation
def verify(d):
 n=d['n'];Q=[{tuple(f)for f in p}for p in d['pages']];E=set.union(*Q)
 assert n==11 and len(E)==44 and not Q[0]&Q[1] and E==set(map(tuple,d['edges']))
 for q,s in zip(Q,d['rot']):planar_rotation(n,q,s)
 x,y=d['entry'];u,v=d['exit'];g,h=d['guards'];old=set(range(n))-{x,y,g,h}
 assert len(old)==7 and {u,v}<=old and e(g,h)in E
 assert set(combinations(sorted(old),2))-{e(u,v)}=={e0 for e0 in E if set(e0)<=old}
 assert all(sum(e(s,i)in E for i in (x,y))==1 for s in old)
 assert all(e(s,k)in E for s in old for k in (g,h))
 assert all(sum(e(k,i)in E for i in (x,y))==1 for k in (g,h))
 b=d['shared'];assert b in (g,h)
 for p in Q:
  seen={x};todo=[x]
  for s in todo:
   for a0,a1 in p:
    a=a1 if s==a0 else a0 if s==a1 else None
    if a is not None and a!=b and a not in seen:seen.add(a);todo.append(a)
  assert y not in seen
 w=[6,6,0,0,1,2,3,4,5,7,8];assert all(w[a]!=w[b]for a,b in E)
 print('Verified native 11/44 one-shared-guard delay, page sizes',list(map(len,Q)))
if __name__=='__main__':verify(json.loads(Path(__file__).with_name('chart.json').read_text()))
