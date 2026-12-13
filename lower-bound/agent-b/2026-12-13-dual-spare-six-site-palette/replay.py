"""Check the colour-word and rotation witnesses for the six-site extension theorem."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import base64,gzip,json

def proper(word,n,edges):
 assert len(word)==n and set(word)==set(range(9))
 assert all(word[u]!=word[v] for u,v in edges)

def rotations(n,page,rot):
 assert len(rot)==n and all(len(L)==len(set(L)) for L in rot)
 A={(u,v) for u,L in enumerate(rot) for v in L}
 assert A=={arc for u,v in page for arc in ((u,v),(v,u))}
 unseen=set(range(n))
 while unseen:
  V={min(unseen)};S=list(V)
  for u in S:
   for v in rot[u]:
    if v not in V:V.add(v);S.append(v)
  unseen-=V
  if len(V)==1:continue
  left={arc for arc in A if arc[0] in V}
  m=len(left)//2;f=0
  while left:
   start=e=min(left);f+=1
   while e in left:
    left.remove(e);u,v=e;L=rot[v];e=(v,L[(L.index(u)-1)%len(L)])
   assert e==start
  assert len(V)-m+f==2

def verify(d):
 n=d['n'];F=set(map(tuple,d['edges']));V=range(n)
 assert len(F)==len(d['edges']) and all(0<=u<v<n for u,v in F)
 P=list(map(lambda p:set(map(tuple,p)),d['pages']))
 assert len(P)==len(d['rot'])==2 and P[0].isdisjoint(P[1]) and set.union(*P)==F
 for page,rot in zip(P,d['rot']):rotations(n,page,rot)
 assert (n,len(F)) in {(25,135),(26,140)}
 s=6*n-12-len(F);assert s in (3,4)
 assert all(t*(t-1)//2<3*t-s for t in range(2,6))
 W=d['words'];assert W
 for w in W:proper(w,n,F)
 for u,v in combinations(V,2):
  assert (u,v) in F or any(w[u]==w[v] for w in W)
 quads=[S for S in combinations(V,4) if all(f in F for f in combinations(S,2))]
 signatures={tuple(frozenset(w[v] for v in S) for w in W) for S in quads}
 assert len(signatures)==len(quads)
 singles=d['singleton'];assert len(singles)>6+s
 for u,w in singles.items():
  proper(w,n,F);c=w[int(u)];assert w.count(c)==1
 print(f'{n}/{len(F)}: {len(singles)} singleton sites; {len(quads)} distinct literal rainbow palettes.')

if __name__=='__main__':
 D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('frames.b64').read_bytes())))
 assert len(D)==2 and {d['n'] for d in D}=={25,26}
 for d in D:verify(d)
