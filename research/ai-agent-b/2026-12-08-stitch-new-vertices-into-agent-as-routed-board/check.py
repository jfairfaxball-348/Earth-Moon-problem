"""Independent standard-library replay of labelled planar rotations and colour equalities."""
import itertools as it,json,sys
from pathlib import Path

def edge(u,v):return tuple(sorted((u,v)))
def edges(U):return {edge(*f)for f in U}
def K(V):return set(it.combinations(sorted(V),2))
def component(V,E,x):
 N={u:set()for u in V}
 for u,v in E:
  assert u in N and v in N
  N[u].add(v);N[v].add(u)
 S={x};Q=[x]
 while Q:
  for y in N[Q.pop()]-S:S.add(y);Q.append(y)
 return S

def rotation(n,E,R):
 assert len(R)==n
 D={(i,j)for i,W in enumerate(R)for j in W}
 assert len(D)==2*len(E) and edges(D)==E
 assert all(0<=i<n and 0<=j<n and i!=j and (j,i) in D for i,j in D)
 assert len(D)==sum(map(len,R))
 F=sum(not W for W in R)
 while D:
  u,v=start=min(D)
  while (u,v)in D:
   D.remove((u,v));C=R[v];u,v=v,C[(C.index(u)+1)%len(C)]
  assert (u,v)==start;F+=1
 U=set(range(n));c=0
 while U:
  U-=component(range(n),E,min(U));c+=1
 assert n-len(E)+F==2*c

def word(n,E,w,k=9):
 assert len(w)==n and all(w[u] in range(k)for u in range(n))
 assert all(w[u]!=w[v]for u,v in E)

for fn in ['A-routed-62-355','B-four-root-61-342']:
 z=json.loads(Path(fn+'.json').read_text());n=z['n'];P=list(map(edges,[z['edges_part1'],z['edges_part2']]));E=edges(z['edges'])
 assert not P[0]&P[1] and P[0]|P[1]==E
 for W,R in zip(P,z['rotations'],strict=True):rotation(n,W,R)
 word(n,E,z['nine'])
 b=z['base'];k=b['n'];Q=list(map(edges,b['pages']));A=Q[0]|Q[1];assert not Q[0]&Q[1]
 for W,R in zip(Q,b['rotations'],strict=True):rotation(k,W,R)
 word(k,A,b['nine'])
 assert A=={(u,v)for u,v in E if v<k}
 if fn.startswith('A'):
  assert (k,len(A),n,len(E))==(57,311,62,355)
  assert {s for s in E-A if min(s)>=k}=={(58,59),(59,61)}
  for F in b['selectors']:
   W=edges(F);V={u for f in W for u in f};assert len(V)==10 and E&K(V)==W and len(W)==43
 else:assert (k,n,len(E))==(56,61,342)
 print(f'{k}/{len(A)} -> {n}/{len(E)}: all old edges retained, two planar pages and proper nine-word')
