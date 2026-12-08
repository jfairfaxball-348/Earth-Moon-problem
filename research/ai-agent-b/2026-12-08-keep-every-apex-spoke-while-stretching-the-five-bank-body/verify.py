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
for n,m,M,pages,miss in (
 (16,74,75,[37,37],{(4,6)}),
 (23,106,109,[52,54],{(0,13),(0,18),(3,19)}),
 (30,139,143,[71,68],{(0,13),(9,12),(16,17),(25,27)}),
):
 z=json.loads((P0/f'cap-{n}.json').read_text());assert z['n']==n
 B=[list(range(3*i,3*i+3))for i in range(5)];F=set().union(*(K(A)for A in B))
 F.update(e(u,v)for i,A in enumerate(B)for u,v in it.product(A,B[(i+1)%5]))
 assert len(F)==60 and all(K(A)&F for A in it.combinations(range(15),3))
 size=15
 for s in z.get('stages',[]):
  x,y=s['deleted'];G=s['fresh'];R=set(s['split'])
  assert G==list(range(size,size+7)) and e(x,y)in F
  if s['kind']=='Ore':
   assert set() < R < set(G)
   F|=K(G)|{e(x if u in R else y,u)for u in G}
  else:
   assert s['kind']=='Hajos' and not R
   F|=(K([x,*G])-{e(x,G[0])})|{e(y,G[0])}
  F.remove(e(x,y));size+=7
 assert size==n-1
 S={(v,size)for v in range(size)};H=F|S
 assert len(H)==M and es(z['target'])==H and es(z['missing'])==miss and (es(z['body'])==F if n>16 else z['banks']==B)
 E=es(z['edges']);assert len(E)==m and E==H-miss and S<=E
 P=list(map(es,[z['edges_part1'],z['edges_part2']]));assert not P[0]&P[1] and P[0]|P[1]==E and list(map(len,P))==pages
 for A,R in zip(P,z['rotations'],strict=True):planar(n,A,R)
 w=z['colouring'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in H)
 print('Verified',n,m,pages,'all genuine apex spokes; exact-nine abstract target',M,'missing',sorted(miss))
