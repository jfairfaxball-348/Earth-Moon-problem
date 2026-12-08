"""Verify the literal source, all 147 critical deletions and the reduced partial rotations."""
import itertools as I,json
from pathlib import Path
q=json.loads(Path(__file__).with_name('certificate.json').read_text())
n=q['n'];E=set(map(tuple,q['edges']));assert n==28 and len(E)==148
def stable(k,F):
 return [list(s) for s in I.combinations(range(n),k) if all(e not in F for e in I.combinations(s,2))]
def proper(w,k,F):
 assert len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v] for u,v in F)
proper(q['word'],10,E)
assert stable(3,E)==q['independent_triples'] and len(q['independent_triples'])==548
assert not stable(4,E)
K=[list(s) for s in I.combinations(range(n),8) if all(e in E for e in I.combinations(s,2))]
assert K==q['K8s'] and len(K)==5
assert not any(all(e in E for e in I.combinations(s,2)) for s in I.combinations(range(n),9))
assert {tuple(a['edge']) for a in q['census']}==E
red=E-{(20,27)}
assert red==set(map(tuple,q['reduced']['edges'])) and not stable(4,red)
for a in q['census']:
 e=tuple(a['edge']);F=E-{e}
 assert len(stable(4,F))==a['independent4']
 assert sum(set(e)<=set(s) for s in K)==a['K8_destroyed']
 if e==(20,27):assert a['word'] is None and not a['independent4']
 else:proper(a['word'],9,F);proper(a['word'],9,red-{e})
def rotation(P,R):
 D={(u,v) for u,L in enumerate(R) for v in L}
 assert len(D)==sum(map(len,R))==2*len(P)
 assert all((v,u) in D for u,v in D)
 assert {tuple(sorted((u,v))) for u,v in D}==P
 unseen=set(range(n))
 while unseen:
  C=[unseen.pop()]
  for u in C:
   for v in R[u]:
    if v in unseen:unseen.remove(v);C.append(v)
  L={(u,v) for u in C for v in R[u]};m=len(L)//2;f=int(not m)
  while L:
   a=b=min(L)
   while b in L:
    L.remove(b);u,v=b;b=(v,R[v][(R[v].index(u)+1)%len(R[v])])
   assert b==a;f+=1
  assert len(C)-m+f==2
P=[set(map(tuple,p)) for p in q['reduced']['pages']]
assert not P[0]&P[1] and P[0]|P[1]<=red
assert len(P[0]|P[1])==141 and red-(P[0]|P[1])==set(map(tuple,q['reduced']['missing']))
for p,R in zip(P,q['reduced']['rotations']):rotation(p,R)
print('PASS: 28/147 exact-ten, edge-critical, alpha=3; 141/147 partial planar.')
