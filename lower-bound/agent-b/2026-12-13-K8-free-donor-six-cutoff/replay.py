"""Replay literal donor isomorphisms and the hypotheses of the six-site cutoff."""
import base64,gzip,json
from pathlib import Path
from itertools import combinations
from rotcheck import planar_rotation,e
P=Path(__file__).parent
D=json.loads(gzip.decompress(base64.b85decode(''.join((P/'cert.b85').read_text().split()))))
V=set(range(15))
E=None
def proper(w):
 return len(w)==15 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
for d,x in zip(D['donors'],D['isomorphisms'],strict=True):
 assert len(x)==15 and set(x)==V and d['n']==15
 Q=[set(map(tuple,q))for q in d['pages']];F=set.union(*Q)
 assert not Q[0]&Q[1] and len(F)==73 and F==set(map(tuple,d['edges']))
 for q,r in zip(Q,d['rot']):planar_rotation(15,q,r)
 if E is None:E=F
 assert {e(x[u],x[v])for u,v in F}==E
assert len(D['donors'])==5
G={u for u in V if sum(u in f for f in E)==14};B=V-G
assert len(G)==2 and len(B)==13
assert all(any(e(u,v)in E for u,v in combinations(T,2))for T in combinations(B,3))
assert all(any(e(u,v)not in E for u,v in combinations(T,2))for T in combinations(V,8))
for u,w in D['witness_singleton']:
 assert proper(w)and w.count(w[u])==1
assert {u for u,w in D['witness_singleton']}==B
for p,w in D['witness_pairs']:
 assert proper(w)and w[p[0]]==w[p[1]]
assert {tuple(p)for p,w in D['witness_pairs']}=={(u,v)for u,v in combinations(range(15),2)if(u,v)not in E}
# The two universal guards are singletons automatically in every proper word.
# For r=3,4 the Euler ceiling forces the impossible 3r-C(r,2)<=5.
assert all(3*r-r*(r-1)//2>5 for r in (3,4))
# Check every potentially minimal six-receiver degree pattern. The
# full Hall argument in README then uses only the two old word properties.
from itertools import product
U=list(combinations(range(6),2));types=set()
for k in range(3):
 for O in combinations(U,k):
  req=[4+sum(v in e for e in O)for v in range(6)]
  for a in product(range(3),repeat=6):
   if sum(a)>2-k:continue
   d=[r+i for r,i in zip(req,a)]
   assert 4 in d
   for r in range(1,6):
    for C in combinations(d,r):assert max(9-x for x in C)>=r
   if k==2 and len(set(sum(O,())))==4:assert sorted(d)==[4,4,5,5,5,5]
   types.add(k)
assert types=={0,1,2}
print('Five verified rotations of one 15/73 donor. Explicit singleton and pair witnesses; all six-receiver Hall subpatterns checked.')
