"""Portable replay for a biplanar clique with two different old hue supports."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import base64,gzip,json

def ed(u,v):return tuple(sorted((u,v)))
def clique(X):return set(combinations(sorted(X),2))
def planar(n,P,R):
 assert len(R)==n and all(len(set(A))==len(A) for A in R)
 darts={(u,v) for u,A in enumerate(R) for v in A}
 assert darts=={e for u,v in P for e in ((u,v),(v,u))}
 unseen=set(range(n))
 while unseen:
  root=min(unseen);unseen.remove(root);V=[root]
  for a in V:
   for b in R[a]:
    if b in unseen:unseen.remove(b);V.append(b)
  if len(V)==1:continue
  D={e for e in darts if e[0] in V};m=len(D)//2;f=0
  while D:
   a=b=min(D);f+=1
   while b in D:
    D.remove(b);u,v=b;L=R[v];b=(v,L[(L.index(u)-1)%len(L)])
   assert a==b
  assert len(V)-m+f==2


from packing import solve

def one(d):
 n=d['n'];P=[set(map(tuple,p))for p in d['pages']]
 assert len(P)==len(d['rot'])==2 and not P[0]&P[1]
 F=set.union(*P);assert F==set(map(tuple,d['edges']))
 assert all(0<=u<v<n for u,v in F)
 for p,r in zip(P,d['rot']):planar(n,p,r)
 w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
 if d.get('reserved') is not None:
  r=tuple(d['reserved']);assert r in F
  w=d['before_word'];assert len(w)==n and set(w)==set(range(9)) and w[r[0]]==w[r[1]]
  assert all(w[u]!=w[v]for u,v in F-{r})
 W,C=solve(n,F)
 t=min(W);assert t==d['minimum_triples'] and len(W[t])==9
 if 'canonical_count' in d:assert C[t,'canonical partitions']==d['canonical_count']
 if d['full_nine_core']:assert min(sum(u in p for p in F)for u in range(n))>=9
 print(n,len(F),'minimum triples',t,'canonical min partitions',C[t,'canonical partitions'], 'full nine-core' if d['full_nine_core'] else '')

if __name__=='__main__':
 D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('frames.b64').read_bytes())))
 for g in D:one(g)
