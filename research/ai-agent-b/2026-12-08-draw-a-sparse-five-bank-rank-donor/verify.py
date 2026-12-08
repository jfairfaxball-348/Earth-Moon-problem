import itertools as it,json
from pathlib import Path
def e(a,b):return tuple(sorted((a,b)))
def es(U):return set(map(tuple,U))
def K(V):return set(it.combinations(sorted(V),2))
def planar(n,P,R):
 T={(a,b)for a,S in enumerate(R)for b in S};assert len(T)==2*len(P) and {e(*f)for f in T}==P
 assert len(R)==n and all(len(S)==len(set(S))and all(a in R[b]for b in S)for a,S in enumerate(R))
 z=sum(not S for S in R)
 while T:
  a,b=s=min(T)
  while (a,b)in T:
   T.remove((a,b));S=R[b];a,b=b,S[(S.index(a)+1)%len(S)]
  assert (a,b)==s;z+=1
 c=0;V=set(range(n))
 while V:
  A=[V.pop()];c+=1
  for u in A:
   for v in set(R[u])&V:V.remove(v);A.append(v)
 assert n-len(P)+z==2*c

P0=Path(__file__).resolve().parent
fixtures=list(P0.glob('native-five-bank-*.json'));assert fixtures
for p in fixtures:
 z=json.loads(p.read_text());n=z['n'];rank=z['rank'];A=z['apex'];V=set(range(n));B=z['banks']
 assert len(B)==5 and all(len(b)==3 for b in B)and set().union(*map(set,B))==V-({A}if A is not None else set())
 H=set().union(*(K(S)for S in B))
 H|={e(u,v)for i,S in enumerate(B)for u,v in it.product(S,B[(i+1)%5])}
 assert len(H)==60 and not any(not K(S)&H for S in it.combinations(sorted(V-({A}if A is not None else set())),3))
 F=H|({e(A,u)for u in V-{A}}if A is not None else set())
 assert F==es(z['edges']) and rank==8+int(A is not None)
 P=list(map(es,[z['edges_part1'],z['edges_part2']]));assert not P[0]&P[1]and P[0]|P[1]==F
 for Q,R in zip(P,z['rotations'],strict=True):planar(n,Q,R)
 w=z['colouring'];assert len(w)==n and all(0<=c<rank for c in w)and all(w[u]!=w[v]for u,v in F)
 print('Verified native',n,len(F),'exact rank',rank,'page sizes',list(map(len,P)))
