"""The 12-site geometry and exact ordinary-nine one-hot logic, no solver."""
import json
from pathlib import Path
from itertools import combinations
from rotcheck import planar_rotation,e
d=json.loads((Path(__file__).parent/'cert.json').read_text())
P=[set(map(tuple,q))for q in d['pages']];E=set.union(*P);n=d['n']
L=list(map(tuple,d['flags']));a=next(iter(set.intersection(*map(set,L))))
Y={v for f in L for v in f}-{a}
assert n==12 and len(E)==58 and not P[0]&P[1] and not E&set(L)
assert len(Y)==3 and all(e(x,y)in E for x,y in combinations(Y,2))
for q,r in zip(P,d['rot']):planar_rotation(n,q,r)
assert set(d['words'])=={'001','010','100'}
for s,w in d['words'].items():
 assert len(w)==n and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in E)
 assert ''.join(str(int(w[u]==w[v]))for u,v in L)==s
def exists_colouring(F,k):
 def complete(Z):return all(e(x,y)in F for x,y in combinations(Z,2))
 if any(complete(Z)for Z in combinations(range(n),k+1)):return False
 H=next(Z for t in range(k,0,-1)for Z in combinations(range(n),t)if complete(Z))
 S={i:{v for v in range(n)if v!=i and e(i,v)in F}for i in range(n)}
 W=dict(zip(H,range(len(H))))
 def visit():
  if len(W)==n:return True
  D={i:set(range(k))-{W[j]for j in S[i]&W.keys()}for i in range(n)if i not in W}
  v=min(D,key=lambda u:len(D[u]))
  for c in sorted(D[v]):
   W[v]=c
   if visit():return True
   del W[v]
  return False
 return visit()
assert not exists_colouring(E|set(L),9)
print('Verified 12/58 native one-hot selector and 10-restored graph; old chart admits 8:',exists_colouring(E,8))
print('Actual pages:',list(map(len,P)),'actual marked triangle:',sorted(Y))
# Protected tip triangle; every one of the other 55 real edges is
# essential to the positive relation in this exact labelled selector.
T={e(u,v)for u,v in combinations(Y,2)}
assert len(E-T)==55
assert all(exists_colouring((E-{f})|set(L),9)for f in E-T)
assert not exists_colouring(E,8)
print('All 55 nontriangle contacts are essential to the all-different exclusion.')
