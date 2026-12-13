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


def body(F,V):
 S={u for u in V if all(ed(u,v) in F for v in V-{u})}
 R=V-S;assert len(V)==11 and len(S)==6 and len(R)==5
 assert clique(S)|{ed(a,b) for a in S for b in R}<=F
 E=F&clique(R);assert len(E)==5 and all(sum(u in f for f in E)==2 for u in R)
 # A simple 2-regular graph on five sites is exactly C5.
 return clique(V)&F

def verify(d):
 n=d['n'];P=[set(map(tuple,p)) for p in d['pages']]
 assert len(P)==len(d['rot'])==2 and not P[0]&P[1]
 F=set.union(*P);assert all(0<=u<v<n for u,v in F)
 assert F==set(map(tuple,d['edges'])) and (n,len(F))==(25,126)
 for p,r in zip(P,d['rot']):planar(n,p,r)
 V=[set(range(11)),set(range(14,25))]
 O=[body(F,U) for U in V]
 assert all(len(S)==50 for S in O)
 r,pq=[u for u,_ in d['alias_guards']]
 H=[set(Q) for _,Q in d['alias_guards']]
 assert (r,pq)==(11,d['virtual'][0]) and pq in V[0]
 assert all(Q<=U and len(Q)==2 for Q,U in zip(H,V))
 assert all(ed(a,b) in F for a,U,Q in zip((r,pq),V,H) for b in U-Q)
 assert all(ed(a,b) not in F for a,Q in zip((r,pq),H) for b in Q)
 q,q2=d['virtual'][1],25-d['virtual'][1];assert {q,q2}=={12,13}
 assert set(d['quartet'])=={r,pq,q,q2}
 assert {ed(r,pq),ed(q,q2),ed(pq,q2)}<=F
 assert ed(pq,q) not in F
 assert all(ed(u,v) in F for u in (q,q2) for v in H[0])
 assert all(ed(q,v) in F for v in H[1])
 # Both old bodies require nine hues. Thus each reader's colour equals
 # one of its probe colours. All six inequalities on the quartet follow
 # from the three real edges and these two exact coverage transfers.
 A=set(d['quartet']);B=set(d['subst_support'])
 assert B==A-{r}|H[0]
 assert len(A&B)==3 and not clique(A&B)<=F
 w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v] for u,v in F)
 return frozenset(F)

D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('frames.b64').read_bytes())))
assert len(D)==len({verify(d) for d in D})
print(len(D),'verified two-body quartet frames; two hue-preserving substitutions, no triangle in the common attachment.')
