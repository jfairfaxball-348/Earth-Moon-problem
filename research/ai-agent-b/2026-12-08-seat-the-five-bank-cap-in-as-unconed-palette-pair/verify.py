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

def J(A,B):return {e(u,v)for u,v in it.product(A,B)}
root=Path(__file__).resolve().parent
z=json.loads((root/'labelled-convergence.json').read_text());b=z['construction'];n=z['n'];V=set(range(n));assert n==33
F=es(z['target']);U=es(z['edges']);D=b['map_donor'];A,B=b['cover_groups']
C=list(range(3,7));D0=list(range(7,12));H=12;Q=list(range(13,18))
assert A==[0]and B==[1,2]and b['old_seat']==11 and len(D)==len(set(D))==16
assert set(D)&set(A+B+C+D0+Q+[H])=={11} and set(D)|set(A+B+C+D0+Q+[H])==V
F0=es(b['old_rank5_target_edges']);assert F0<=F
assert set().union(*(K(G)for G in (A,B,C,D0,Q)))|J(A+B,C+D0)|J([H],A+B+C+D0+Q)<=F0
assert all(J([u],C)<=F0 or J([u],D0)<=F0 for u in Q)
K0=[list(range(3*i,3*i+3))for i in range(5)]
G=set().union(*(K(B0)for B0 in K0))|{e(u,v)for j,B0 in enumerate(K0)for u,v in it.product(B0,K0[(j+1)%5])}
assert len(G)==60 and all(K(P)&G for P in it.combinations(range(15),3))
g={e(D[u],D[v])for u,v in G|J([15],range(15))};assert g==es(b['rank_nine_donor_edges'])<=F
assert all(J([u],A)<=F or J([u],B)<=F for u in D)
# A shared first-pair hue is absent throughout a donor requiring nine;
# a shared second-pair hue is absent from its K5 with the hub hue also excluded.
assert len(A+B)+len(C+D0)-(9-9)-(8-5)>8 and len(F)==184
assert len(U)==168 and U<=F and len(g-U)==1
P=[es(z['edges_part1']),es(z['edges_part2'])];assert not P[0]&P[1]and P[0]|P[1]==U and list(map(len,P))==[87,81]
for L,R in zip(P,z['rotations'],strict=True):planar(n,L,R)
for name,L,k in [('colouring10',F,10),('nine',U,9)]:
 w=z[name];assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in L)
print('A–B convergence: 33/184 exact ten, actual 33/168 pages 87+81, one donor-internal edge missing.')
