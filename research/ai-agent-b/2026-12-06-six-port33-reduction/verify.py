"""Replay the exact K9-free five-port augmentation closure on two labelled roots."""
import argparse,collections,functools,gzip,itertools as I,json
from pathlib import Path
def edge(u,v):return min(u,v),max(u,v)
def clashes(n,E,p):
 assert len(p)==n and all(type(x)==int and 0<=x<9 for x in p)
 return {e for e in E if p[e[0]]==p[e[1]]}
def certify(n,E,R,P,select=False):
 ids={e:i for i,e in enumerate(sorted(E))};K={};F=collections.defaultdict(list)
 for j,Q in enumerate(R):
  assert len(Q)==len(set(Q))==9 and all(0<=x<n for x in Q)
  h=sum(1<<ids[e] for e in I.combinations(sorted(Q),2));K[h]=j
 U=[clashes(n,E,p) for p in P]
 for j,Q in enumerate(U):
  if not Q:return [],[j],0
  x=sum(1<<ids[e] for e in Q);v=x
  while v:
   b=v&-v;v^=b;F[b].append((x^b,j))
 K0=set();P0=set();checks=0
 def permitted(X,D):
  z=0;used=[]
  while X:
   a=X&-X;X^=a
   b=next((j for x,j in F[a] if x&D==x),None)
   if b is None:z|=a
   else:used.append(b)
  return z,used
 @functools.lru_cache(None)
 def verify(D):
  nonlocal checks
  checks+=1;P1=[(v,k) for v,k in K.items() if not D&v]
  assert checks<100000, "replay node cap"
  if not P1:return False
  X,j,Z=min(((lambda x: (x[0],k,x[1]))(permitted(v,D)) for v,k in P1),key=lambda z:(z[0].bit_count(),z[0],z[1]))
  K0.add(j);P0.update(Z)
  while X:
   z=X&-X;X^=z
   if not verify(D|z):return False
  return True
 assert verify(0)
 return sorted(K0),sorted(P0),checks

def audit(data):
 base={};roots={}
 for r in data['roots']:
  n=r['n'];E=set(map(tuple,r['edges']));assert all(0<=u<v<n for u,v in E)
  roots[r['id']]=r;base[r['id']]=E
 old={};cover=collections.defaultdict(set);counts=collections.Counter();nodes=0
 for i,r in enumerate(data['augmentations']):
  assert i==r['index']
  x=r['root'];n=roots[x]['n'];E=base[x];V=r['ports']
  assert len(V)==len(set(V))==roots[x].get('port_size',5) and all(0<=v<n for v in V)
  A={edge(u,v) for u,v in I.combinations(V,2)}-E;H=E|A
  if 'representative' in r:
   j=r['representative'];m={int(a):b for a,b in r['mapping'].items()}
   assert j<i and set(m)==set(m.values())==set(range(n))
   assert {edge(m[u],m[v]) for u,v in H}==old[j]
   counts['isomorphic']+=1
  else:
   _,_,q=certify(n,H,r['cliques'],r['palettes']);nodes+=q;counts['exact_covers']+=1
  old[i]=H;cover[x].add(frozenset(A))
 for x,r in roots.items():
  n=r['n'];E=base[x];P=r['rainbow_palettes'];D=collections.defaultdict(int);R=collections.Counter()
  for j,p in enumerate(P):
   assert not clashes(n,E,p)
   U=collections.defaultdict(list)
   for i,c in enumerate(p):U[c].append(i)
   for z in U.values():
    for e in I.combinations(z,2):D[e]|=1<<j
  full=(1<<len(P))-1
  r0=r.get('port_size',5)
  for z in I.combinations(range(n),r0):
   v=0
   for e in I.combinations(z,2):v|=D[e]
   if v!=full:R['rainbow']+=1;continue
   H=set(I.combinations(z,2))-E
   if any(H<=A for A in cover[x]):R['augmented_subgraph_cover']+=1
   else:
    assert any(set(v)<=set(z) for v in data['unclassified_seeds'])
    R['unresolved']+=1
  assert r['counts']==dict(R)
  print(n,dict(R),f'{r0}-vertex sets',flush=True)
 print(dict(counts),'logical branch nodes:',nodes)
if __name__=='__main__':
 p=Path(__file__).with_name('evidence.json.gz')
 with gzip.open(p,'rt') as f:audit(json.load(f))
