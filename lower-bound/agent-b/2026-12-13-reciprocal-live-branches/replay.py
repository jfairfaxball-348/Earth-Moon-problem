"""Literal mounting and full root palette replay for the 49-site double carry."""
from itertools import product
import json
from pathlib import Path
from rootcheck import read
from guardcheck import replay,word
from rotcheck import e,planar_rotation
from cellcheck import check
ROOTS={(r['root']['source'],tuple(r['held'])):r for r in read('root.b85')}
def ext(cell,names):
 E=set(map(tuple,cell['edges']));w=dict(names);V=sorted(set(range(11))-set(w))
 C=[{u for u in range(11)if u!=v and e(u,v)in E}for v in range(11)]
 def search(i):
  if i==len(V):return tuple(w[u]for u in range(11))
  v=V[i]
  for c in sorted(set(range(9))-{w[u]for u in C[v] if u in w}):
   w[v]=c;W=search(i+1);del w[v]
   if W:return W
 return search(0)
def main(d):
 root0=d['root'];r=ROOTS[(root0['root']['source'],tuple(root0['held']))]
 assert {h:root0[h]for h in ('n','edges','pages','rot','flags','after_modes')}=={h:r[h]for h in ('n','edges','pages','rot','flags','after_modes')}
 replay(r);n=d['n'];F=list(map(tuple,r['flags']));B={e(u,v)for u,v in r['edges']};K={tuple(f)for f in d['edges']}
 V=set(range(35));I={};common=[]
 for mount in d['mounts']:
  c=mount['local'];check(c);J={int(u):v for u,v in mount['map'].items()};U=set(c['ports']);b=mount['branch']
  assert b not in I and F[b]==e(J[0],J[1])and set(J.values())&V=={J[u]for u in U}
  assert len(set(J.values()))==11
  A={e(J[u],J[v])for u,v in c['edges']};assert len(A&B)==5
  B|=A;V|=set(J.values());I[b]=(J,c);common.append({J[u]for u in U-{0,1}})
 assert n==49 and K==B and len(K)==253 and len(I)==2 and V==set(range(n))
 Q=[set(map(tuple,p))for p in d['pages']]
 assert not Q[0]&Q[1] and K==set.union(*Q)
 for q,R in zip(Q,d['rot']):planar_rotation(n,q,R)
 word(d['word9'],K,n)
 # Any upper certificate for each remaining root pattern may be extended
 # directly because the children overlap only on already assigned sites.
 W=[]
 for pat,w0 in r['after_modes'].items():
  w=w0+[None]*14
  for b,(J,c)in I.items():
   L=ext(c,{u:w[J[u]]for u in c['ports']});assert L
   for u in set(range(11))-set(c['ports']):w[J[u]]=L[u]
  word(w,K,n);assert pat==''.join(str(int(w[u]==w[v]))for u,v in F);W.append(pat)
 print(f'49/253 exact-nine, whole modes {sorted(W)}, actual common branch guards {common[0]&common[1]}.')
 return W
if __name__=='__main__':
 for d in read('charts.b85'):main(d)
