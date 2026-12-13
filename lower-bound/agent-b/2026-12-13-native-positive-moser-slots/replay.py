"""Independently verify actual pages and ordinary-nine Moser plate modes."""
import json
from pathlib import Path
from itertools import combinations,product
from rotcheck import planar_rotation,e
D=json.loads((Path(__file__).parent/'cert.json').read_text())
spindle={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
F={e(u+6,v+6)for u,v in spindle}|set(combinations(range(6),2))|set(product(range(6),range(6,13)))
assert len(F)==68
assert not any(all(w[u]!=w[v]for u,v in spindle)for w in product(range(3),repeat=7))
assert any(all(w[u]!=w[v]for u,v in spindle)for w in product(range(4),repeat=7))
# The restored join needs 6+4 colours.
def word(w,E,L,s,k=9):
 assert len(w)==13 and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in E)
 assert ''.join(str(int(w[v]==w[u]))for u,v in L)==s
def clique9(E):
 return next((q for q in combinations(range(13),9)if all(e(a,b)in E for a,b in combinations(q,2))),None)
slots=hard_free=shared=0
for d in D:
 assert d['n']==13
 E=set(map(tuple,d['edges']));L=list(map(tuple,d['flags']));R=[set(map(tuple,q))for q in d['pages']]
 assert len(R)==2 and not R[0]&R[1] and set.union(*R)==E==F-set(L) and len(E)==66
 for q,r in zip(R,d['rot']):planar_rotation(13,q,r)
 assert L[0]!=L[1]and set(d['words'])=={'01','10','11'}
 # 00 would properly colour the restored join, impossible.
 for s,w in d['words'].items():word(w,E,L,s)
 if d['eight']:word(d['eight'],E,[],'',8)
 Q0=[clique9(E|{x})for x in L]
 if not any(Q0):hard_free+=1
 if set(L[0])&set(L[1]):
  shared+=1;v=next(iter(set(L[0])&set(L[1])))
  a=next(x for x in L[0]if x!=v);b=next(x for x in L[1]if x!=v)
  assert e(a,b)not in E
  f={u:(a if u==b else u)for u in range(13)}
  Q={e(f[u],f[v])for u,v in E};assert len(Q)==60
  V=set(f.values());X={u for u in V if sum(u in g for g in Q)==11}
  assert len(X)==5
  U=V-X-{a,v};assert len(U)==5 and e(a,v)not in Q
  assert {e(s,t)for s,t in product([a,v],U)}<=Q
  assert all(sum(e(i,j)in Q for j in U if i!=j)==2 for i in U)
 for s in d['slots']:
  f=tuple(s['slot']);assert f in E and not(set(f)&set(sum(L,())))
  Q=[p.copy()for p in R];Q[s['page']].remove(f)
  for q,r in zip(Q,s['rot']):planar_rotation(13,q,r)
  # 000 would allow restoration of both gaps and the slot.
  assert set(s['words'])=={'001','010','011','100','101','110','111'}
  for t,w in s['words'].items():word(w,E-{f},L+[f],t)
  slots+=1
 print('Verified native plate',d['tag'],L,'single-restoration K9s',Q0,'slots',len(d['slots']))
assert len(D)>=3 and hard_free and shared and slots
print('Verified native plates',len(D),'real positive rail slot poses',slots)
# The disjoint-hub slot (4,5) gives a true one-gap-restorable interface.
a=next(d for d in D if d['tag']=='K6-Moser-1')
assert any(s['slot']==[4,5] for s in a['slots'])
original=set(map(tuple,a['edges']))
for x,y in map(tuple,a['flags']):
 p={u:u for u in range(13)}
 p.update({x:4,4:x,y:5,5:y})
 Q=[{e(p[u],p[v])for u,v in q}for q in a['pages']]
 assert not Q[0]&Q[1] and set.union(*Q)==(original-{(4,5)})|{(x,y)}
 for q,r in zip(Q,a['rot']):
  rr=[None]*13
  for u,W in enumerate(r):rr[p[u]]=[p[v]for v in W]
  planar_rotation(13,q,rr)
print('Both one-gap restorations of the actual (4,5) slot replay planar.')
