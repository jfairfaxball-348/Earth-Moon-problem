"""Check a literal 23-vertex native comparison, and its folded geometry obstruction."""
import json
from itertools import combinations
from pathlib import Path
from rotcheck import e,planar_rotation

d=json.loads((Path(__file__).parent/'wire.json').read_text())
n=d['n'];Q=[set(map(tuple,X))for X in d['pages']];u,v=d['inlet']
assert n==23 and not Q[0]&Q[1]
def reach(A,v,allowed):
 seen={v};todo=[v]
 while todo:
  w=todo.pop()
  for x in A[w]&allowed-seen:seen.add(x);todo.append(x)
 return seen
def graph(V,F):
 A={x:set()for x in V}
 for x,y in F:
  A[x].add(y);A[y].add(x)
 return A
for X,R in zip(Q,d['rot']):
 planar_rotation(n,X,R)
 V=set(range(n)); A=graph(V,X)
 assert v in reach(A,u,V) # Both pages carry a return, not a quiet port.
F=Q[0]|Q[1];W=d['word9']
assert len(F)==120 and e(u,v)not in F and len(W)==n and set(W)==set(range(9))
assert all(W[x]!=W[y]for x,y in F)
S=set(range(n))-{v}; B={e(u if x==v else x,u if y==v else y)for x,y in F}
assert len(B)==120 and all(x!=y for x,y in B)
A=graph(S,B)
# Fix any eight-clique to the first eight colours; this does not lose a colour orbit.
clique=next(K for K in combinations(sorted(S,key=lambda x:len(A[x]),reverse=True),8)if all(e(x,y)in B for x,y in combinations(K,2)))
C=dict(zip(clique,range(8)));calls=0
def extends(left):
 global calls
 calls+=1
 if not left:return True
 V={x:set(range(9))-{C[y]for y in A[x]&C.keys()}for x in left}
 x=min(V,key=lambda x:(len(V[x]),-len(A[x]),x))
 for c in sorted(V[x]):
  C[x]=c
  if extends(left-{x}):return True
  del C[x]
 return False
assert not extends(S-C.keys())
# A 3-cut in any plane triangulation induces a triangle. At 22/120
# both hypothetical sheets must be triangulations, but the union misses a cut edge.
cuts=[K for K in combinations(sorted(S),3)
      if sum(e(x,y)in B for x,y in combinations(K,2))==2
      and len(reach(A,min(S-set(K)),S-set(K)))!=len(S)-3]
assert cuts
print('Native inequality',n,len(F),tuple(map(len,Q)),'port',(u,v))
print('Folded obstruction',len(S),len(B),'nontriangle three-cut',cuts[0],'pinned search nodes',calls)
