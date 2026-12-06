"""Replay the palette and literal K9 proof of complete port closure."""
import argparse,collections,functools,gzip,itertools as I,json,math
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

def orbit_choices(n,q,groups):
 if not groups:
  yield from ((x,1) for x in I.combinations(range(n),q));return
 def go(i,k):
  if i==len(groups):
   if not k:yield [],1
   return
  S=groups[i]
  for j in range(min(k,len(S))+1):
   for A,w in go(i+1,k-j):yield S[:j]+A,w*math.comb(len(S),j)
 for A,w in go(0,q):yield tuple(sorted(A)),w
def audit(data):
 n=data['n'];k=data['port_size'];E=set(map(tuple,data['edges']));assert len(E)==len(data['edges']) and all(0<=u<v<n for u,v in E)
 groups=data.get('groups');rows={};old=[];used=collections.Counter()
 if groups:
  assert sorted(v for A in groups for v in A)==list(range(n))
  N={u:{v for v in range(n) if edge(u,v) in E} for u in range(n)}
  for A in groups:
   for u,v in I.combinations(A,2):assert N[u]-{v}==N[v]-{u}
 assert type(k)==int and 1<=k<=n
 for r in data['host_proofs']:
  V=r['ports'];assert len(V)==len(set(V))==k and all(0<=v<n for v in V)
  A=set(I.combinations(sorted(V),2))-E;H=E|A
  assert A<=H
  _,_,q=certify(n,H,r['cliques'],r['palettes'])
  old.append(H);used['representatives']+=1;used['proof_branch_nodes']+=q;used['palettes']+=len(r['palettes'])
 for r in data['transport']:
  V=tuple(r['ports']);assert len(V)==len(set(V))==k and list(V)==sorted(V) and all(0<=v<n for v in V)
  j=r['host'];assert 0<=j<len(old)
  A=set(I.combinations(V,2))-E;H=E|A
  m=r.get('mapping',list(range(n)))
  assert len(m)==n and set(m)==set(range(n))
  assert {edge(m[u],m[v]) for u,v in H}<=old[j]
  assert V not in rows;rows[V]='literal' if m==list(range(n)) else 'relabelled'
 P=data['rainbow_palettes'];D=collections.defaultdict(int);counts=collections.Counter()
 for j,p in enumerate(P):
  assert not clashes(n,E,p)
  U=collections.defaultdict(list)
  for i,c in enumerate(p):U[c].append(i)
  for z in U.values():
   for e in I.combinations(z,2):D[e]|=1<<j
 full=(1<<len(P))-1
 left=set(rows)
 for z,w in orbit_choices(n,k,groups):
  v=0
  for e in I.combinations(z,2):v|=D[e]
  if v!=full:counts['rainbow']+=w;assert z not in rows
  elif z in rows:counts[rows[z]]+=w;left.remove(z)
  else:counts['unresolved']+=w
 assert not left and sum(counts.values())==math.comb(n,k)
 assert dict(counts)==data['counts']
 print(n,dict(counts),dict(used))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('evidence',type=Path,nargs='?',default=Path(__file__).with_name('evidence.json.gz'));a=p.parse_args()
 with gzip.open(a.evidence,'rt') as f:audit(json.load(f))
