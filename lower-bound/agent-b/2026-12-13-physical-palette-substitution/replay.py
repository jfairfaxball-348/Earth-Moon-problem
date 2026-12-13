"""Portable replay for a biplanar clique with two different old hue supports."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import json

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

def colours(n,F):
 adj=[set() for _ in range(n)]
 for a,b in F:adj[a].add(b);adj[b].add(a)
 for k in range(9,0,-1):
  S=next((X for X in combinations(range(n),k) if clique(X)<=F),None)
  if S is not None:break
 W=dict(zip(S,range(k)))
 def rec(U):
  if not U:yield [W[i] for i in range(n)];return
  L={i:set(range(9))-{W[x] for x in adj[i]&W.keys()} for i in U}
  v=min(U,key=lambda i:(len(L[i]),-len(adj[i]),i))
  for c in sorted(L[v]):
   W[v]=c;yield from rec(U-{v});del W[v]
 yield from rec(set(range(n))-set(S))

D=json.loads(Path(__file__).with_name('frame.json').read_text())
n=D['n'];m=D['base']['n'];P=[set(map(tuple,p)) for p in D['pages']]
assert len(P)==2 and not P[0]&P[1]
F=set.union(*P);assert all(0<=u<v<n for u,v in F)
assert F==set(map(tuple,D['edges'])) and (n,len(F))==(17,83)
for p,r in zip(P,D['rot']):planar(n,p,r)
Q={tuple(e) for p in D['base']['pages'] for e in p}
T=D['quartet'];A=D['contacts'];U=list(range(m,n));assert len(U)==3
assert T==[0,11,12,13] and A==[[0,1,7,12,13],T,[0,1,7,12,13]]
assert F==Q|clique(U)|{ed(u,v) for v,X in zip(U,A) for u in X}
w=D['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v] for u,v in F)
# Independently check the substitution on the old frame, so it remains
# valid when this interface is transferred to a different outside graph.
base=0
for w in colours(m,Q):
 assert len({w[u] for u in T})==4
 assert w[11] in (w[1],w[7])
 assert all({w[u] for u in T}<={w[u] for u in S} for S in A)
 base+=1
census=0
for w in colours(n,F):
 assert len({w[u] for u in T+U})==7
 census+=1
assert base and census==D['exact_normalized_nine_words']==6480
print('Verified both planar layers,',base,'old words,',census,'whole nine-words; seven forced distinct terminal hues.')
