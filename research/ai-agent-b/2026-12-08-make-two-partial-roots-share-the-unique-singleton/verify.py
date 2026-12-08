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

home=Path(__file__).resolve().parent
for name,m,pages in [('twin',91,[45,46]),('distinct',89,[47,42])]:
 z=json.loads((home/f'{name}-omissions-19.json').read_text())
 n=z['n'];A=z['banks'];V=set(range(17));assert n==19 and len(A)==5 and sorted(sum(A,[]))==list(range(17))
 D=set().union(*(K(A[j]+A[(j+1)%5])for j in range(5)))
 assert len(D)==76 and all(K(X)&D for X in it.combinations(sorted(V),3))
 U=list(map(set,z['omissions']));assert len(U)==2 and bool(U[0]&U[1]) and all(K(S)<=D and len(S)==8 for S in U)
 assert (U[0]==U[1])==(name=='twin')
 F=D|{e(p,q)for p,S in zip((17,18),U,strict=True)for q in V-S}
 assert F==es(z['target']) and len(F)==94
 for Q,M,k in [(F,'target_nine',9),(es(z['edges']),'nine',9)]:
  w=z[M];assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in Q)
 w=z['target_nine'];assert w[17]==w[18] and sum(w[v]==w[17]for v in V)==1
 N=es(z['edges']);P=[es(z['edges_part1']),es(z['edges_part2'])]
 assert N==P[0]|P[1]<=F and not P[0]&P[1] and len(N)==m and list(map(len,P))==pages and es(z['missing'])==F-N<=D
 for L,R in zip(P,z['rotations'],strict=True):planar(n,L,R)
 print(f'{name}: 19/94 exact-nine same-hue target; native 19/{m} parts {pages}; all 18 root contacts drawn')
