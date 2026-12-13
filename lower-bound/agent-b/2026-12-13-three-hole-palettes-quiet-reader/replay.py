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

def pages(d):
 n=d['n'];P=[set(map(tuple,p)) for p in d['pages']];E=set.union(*P)
 assert len(P)==len(d['rot'])==2 and not P[0]&P[1]
 assert all(0<=a<b<n for a,b in E)
 assert E==set(map(tuple,d['edges']))
 for p,r in zip(P,d['rot']):planar(n,p,r)
 return E

def word(d,E,w):
 n=d['n'];assert len(w)==n and set(w)==set(range(9))
 assert all(w[u]!=w[v] for u,v in E)

def verifies(d):
 n=d['n'];F=pages(d);assert (n,len(F)) in ((14,67),(25,127))
 Q=set(d['quartet']);assert len(Q)==4
 V=[set(range(11))]+([set(range(14,25))] if n==25 else [])
 L={r:set(H) for r,H in d['alias_guards']}
 for U,(r,H) in zip(V,L.items()):
  F0=body(F,U);assert len(F0)==50 and len(H)==3
  hubs={u for u in U if all(ed(u,w)in F for w in U-{u})}
  assert len(H&hubs)==2 and len(H-hubs)==1
  assert r in Q-U and {u for u in U if ed(u,r)in F}==U-H
  # Every single added spoke still leaves at least one old hub absent,
  # so no literal K9 forms in this local graph. Nevertheless, with
  # m=58 and total deficit two, any planar split has both sheets connected.
  assert len({ed(r,u)for u in U-H}|F0)==58
 assert all(any(a in L and all(ed(b,z)in F for z in L[a])for a,b in ((u,v),(v,u)))for u,v in clique(Q)-F)
 word(d,F,d['word9'])

def outside(d):
 F=pages(d);assert (d['n'],len(F))==(14,65)
 Z=set(range(3));V=set(range(3,14));H=set(map(tuple,d['outside']));W=set(range(6,11))
 A=clique(set(range(6)))-{(0,1)}
 HH=[A|(clique({0,*W})-{(0,6)})|{(1,6)}]
 HH += [A|clique(W)|{ed(0,u)for u in range(6,6+k)}|{ed(1,u)for u in range(6+k,11)}for k in (1,2)]
 assert H in HH
 assert F==clique(Z)|{ed(a,b)for a in Z for b in V}|{ed(a+3,b+3)for a,b in H}
 word(d,F,d['word9'])

D=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('frames.b64').read_bytes())))
for d in D['quartets']:verifies(d)
for d in D['exteriors']:outside(d)
for d in D['quiet_readers']:
 F=pages(d);n=d['n'];assert(n,len(F))==(12,57)
 U=set(range(11));G=body(F,U);r=d['reader'];H=set(d['holes'])
 assert len(H)==4 and F-G=={ed(r,u)for u in U-H}
 assert d['quiet'] in H and all(d['quiet'] not in p for p in d['pages'][1])
 word(d,F,d['word9'])
 print('Independent labelled quiet four-hole reader',d['quiet'],d['holes'])
d=D['open_spoke'];F=pages(d);assert(d['n'],len(F))==(12,59)
q=D['quartets'][0];r=q['quartet'][1];r=q['alias_guards'][0][0];G=pages(q);A=set(range(12))
assert F=={p for p in G if set(p)<=A}|{tuple(d['one_added_spoke'])}
word(d,F,d['word9'])
print('Checked',len(D['quartets']),'three-hole palettes,',len(D['exteriors']),'native sparse exteriors, and one real local aperture.')
