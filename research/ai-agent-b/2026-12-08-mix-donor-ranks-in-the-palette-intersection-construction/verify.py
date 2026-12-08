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

def J(U,V):return {e(x,y)for x,y in it.product(U,V)}
def clique(V,F,k):
 A={u:sum(1<<v for v in V if e(u,v)in F)for u in V}
 def C(S,k):
  while S.bit_count()>=k:
   z=S&-S;S-=z
   if k==1 or C(S&A[z.bit_length()-1],k-1):return True
  return False
 return C(sum(1<<v for v in V),k)
root=Path(__file__).resolve().parent
for n,me,mp,pages,ranks in [(28,154,135,[68,67],[7,7]),(33,184,160,[82,78],[8,5])]:
 z=json.loads((root/f'target-{n}.json').read_text());b=z['blueprint'];U=b['core'];a=b['apex'];V=set(range(n))
 assert z['n']==n and a==n-1 and len(U)==4
 F=set.union(*(K(S)for S in U))|J(U[0]+U[1],U[2]+U[3]);used=sum(U,[])
 for i,d in enumerate(b['donors']):
  R=d['labels'];G=d['donor_internal'];L=set(d['owner0']);assert L<=set(R);used+=R
  if G['kind']=='clique':
   W=K(R);r=len(R)
  else:
   assert G['kind']=='cycle-clique-banks';B=G['banks'];X=G['joined']
   assert len(B)==5 and all(len(Y)==len(B[0])for Y in B) and sorted(sum(B,[])+X)==list(range(len(R)))
   Z=set().union(*(K(Y)for Y in B))
   Z|={e(u,v)for k,Y in enumerate(B)for u,v in it.product(Y,B[(k+1)%5])}
   assert all(K(Y)&Z for Y in it.combinations(sorted(sum(B,[])),3))
   Z|=K(X)|J(X,sum(B,[]));W={e(R[u],R[v])for u,v in Z};r=(sum(map(len,B))+1)//2+len(X)
  assert r==ranks[i]==d['rank']
  F|=W|J(L,U[2*i])|J(set(R)-L,U[2*i+1])
 assert sorted(used+[a])==list(range(n))
 # In an eight-word each pair overlap <=8-rank, and the pair unions
 # are disjoint. The sum below makes the body require at least nine.
 assert len(sum(U,[]))+sum(ranks)-16>8
 F|=J([a],V-{a})
 assert len(F)==me and F==es(z['target']) and not clique(V,F,9) and clique(V,K(V)-F,4)
 N=es(z['edges']);assert len(N)==mp and N<=F and J([a],V-{a})<=N and F-N==es(z['missing'])
 P=[es(z['edges_part1']),es(z['edges_part2'])];assert list(map(len,P))==pages and not P[0]&P[1]and P[0]|P[1]==N
 for X0,R0 in zip(P,z['rotations'],strict=True):planar(n,X0,R0)
 for name,X,k in [('colouring10',F,10),('nine',N,9)]:
  w=z[name];assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in X)
 print(f'{n}/{me} exact ten; ranks {ranks}; {n}/{mp} physical pages {pages}; no nine-colour obstruction claimed for the physical drawing')
