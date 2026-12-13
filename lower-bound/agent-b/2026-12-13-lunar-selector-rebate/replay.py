"""Replay a colouring packing lower bound, without any SAT dependency."""
from itertools import combinations
import json
from pathlib import Path
from rotcheck import e,planar_rotation
P=Path(__file__).resolve().parent
def verify(d):
 H=d['old_chart'];n=H['n'];I=H['inlet'];R=H['reserve'];U=H['old_labels']
 Q=[{tuple(f)for f in q}for q in H['pages']];E=set.union(*Q)
 assert not Q[0]&Q[1]
 for q,z in zip(Q,H['rot']):planar_rotation(n,q,z)
 assert all(any(all(i not in f for f in q)for i in I)for q in Q)
 J=H['quotient'];Z={int(u):v for u,v in J['merge'].items()}
 E1={e(Z[u],Z[v])for u,v in E}
 assert J['n']==n-1 and len(set(Z.values()))==n-1 and Z[I[0]]==Z[I[1]]
 assert len(E1)==len(E)
 cap=6*(n-1)-12-len(E1);assert cap==d['cap']==5
 w0=H['equal_before'];assert w0[I[0]]==w0[I[1]] and w0[R[0]]==w0[R[1]] and all(w0[u]!=w0[v]for u,v in E-{tuple(R)})
 allowed={e(u,v)for u in U for v in R if e(u,v)not in E and (d.get('all_contacts',False)or w0[u]!=w0[v])}
 assert allowed==set(map(tuple,d['allowed']))
 totals={f:0 for f in allowed}
 total=0
 for a in d['words']:
  w=a['word'];assert len(w)==n and set(w)<=set(range(9)) and w[I[0]]==w[I[1]] and all(w[u]!=w[v]for u,v in E)
  S={f for f in allowed if w[f[0]]==w[f[1]]};assert S==set(map(tuple,a['conflicts']))
  k=a['weight'];assert type(k)is int and k>0
  for f in S:totals[f]+=k
  total+=k
 assert all(q0<=d['scale']for q0 in totals.values())
 assert total==d['total'] and total>cap*d['scale']
 print('Any closure in the stated fixed-chart additive lane needs at least',(total+d['scale']-1)//d['scale'],'spokes; native quotient permits only',cap)
if __name__=='__main__':verify(json.loads((P/'fixed-before.json').read_text()))

from functools import lru_cache
from base64 import b85decode
from gzip import decompress
def verify_all(d):
 H=d['old_chart'];V=H['old_labels'];a,b=H['inlet'];z,t=H['reserve'];n=H['n']
 Q=[{tuple(e0)for e0 in p}for p in H['pages']];E=set.union(*Q)
 assert not Q[0]&Q[1]
 for q,r in zip(Q,H['rot']):planar_rotation(n,q,r)
 assert all(any(all(v not in f for f in q)for v in (a,b))for q in Q)
 assert all(any(e(v,u)in E for u in (a,b))for v in V+[z,t])
 K={int(u):v for u,v in H['quotient']['merge'].items()}
 assert K[a]==K[b] and len(set(K.values()))==n-1
 assert len({e(K[u],K[v])for u,v in E})==len(E)
 assert 6*(n-1)-12-len(E)==d['cap']==5
 J={u:i for i,u in enumerate(V)};m=len(V);F=(1<<m)-1;A=[0]*m
 for u,v in combinations(V,2):
  if e(u,v)in E:i,j=J[u],J[v];A[i]|=1<<j;A[j]|=1<<i
 S={}
 def visit(x,ban,pot):
  if x:S[x]=ban
  while pot:
   b0=pot&-pot;pot-=b0;i=b0.bit_length()-1
   visit(x|b0,ban|A[i],pot&~A[i])
 visit(0,0,F)
 X=[[(s,nn)for s,nn in S.items()if s>>i&1]for i in range(m)]
 for row in X:row.sort(key=lambda v:-v[0].bit_count())
 @lru_cache(None)
 def color(mask,k):
  if not mask:return True
  if k<1:return False
  if mask.bit_count()<=k:return True
  if k==1:return mask in S
  u=max((i for i in range(m)if mask>>i&1),key=lambda i:(A[i]&mask).bit_count())
  return any(color(mask^s,k-1)for s,nn in X[u]if s&mask==s and not(mask&~(s|nn)))
 assert color(F,8) and not color(F,7)
 common=sum(1<<i for i,u in enumerate(V)if e(u,z)not in E and e(u,t)not in E)
 anchors={tuple(u for i,u in enumerate(V)if s>>i&1)for s in S if s&common==s and color(F^s,7)}
 assert not d['unchecked'] and anchors=={tuple(c['anchor'])for c in d['cases']} and len(anchors)==19
 floors=[]
 for c in d['cases']:
  Q={e(g,u)for g in (z,t)for u in V if u not in c['anchor'] and e(g,u)not in E};weights={q:0 for q in Q};total=0
  for w in c['words']:
   y=w['word'];assert len(y)==n and set(y)<=set(range(9)) and y[a]==y[b] and all(y[u]!=y[v]for u,v in E)
   C={q for q in Q if y[q[0]]==y[q[1]]}
   assert C==set(map(tuple,w['conflicts'])) and w['weight']>0
   total+=w['weight']
   for q in C:weights[q]+=w['weight']
  assert all(z0<=c['scale']for z0 in weights.values())
  assert c['total']==total and total>d['cap']*c['scale']
  floors.append((total+c['scale']-1)//c['scale'])
 print('Verified all 19 before supports; minimum certified spoke floor',min(floors),'versus',d['cap'])
if __name__=='__main__':verify_all(json.loads(decompress(b85decode(''.join((P/'all-before.b85').read_text().split())))))
