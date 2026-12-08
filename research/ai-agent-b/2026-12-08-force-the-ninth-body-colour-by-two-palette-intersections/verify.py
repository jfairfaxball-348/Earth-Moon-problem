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

def join(U,V):return {e(x,y)for x in U for y in V}
root=Path(__file__).resolve().parent
z=json.loads((root/'labelled-26-125-to-142.json').read_text())
V=set(range(26));n=z['n'];b=z['blueprint'];B={int(u):S for u,S in b['blocks'].items()}
assert n==26 and sorted(sum(B.values(),[]))==list(range(n))
assert list(map(len,(B[u]for u in range(11))))==[3,4,2,2,2,3,2,2,3,2,1]
Q0=B[0]+B[3];Q1=B[1]+B[2];A,=B[10]
assert A==25 and b['apex']==A
core=set.union(*(K(B[u])for u in range(4)))|join(Q0,Q1)
F=core.copy()
for x,y,Js,Hs in [(3,0,[4,5],[6]),(2,1,[8,9],[7])]:
 J=sum([B[u]for u in Js],[]);H=sum([B[u]for u in Hs],[])
 assert len(J)+len(H)==7
 F|=K(J+H)|join(J,B[x])|join(H,B[y])
 # In an eight-colouring the pair shares at most one colour: each
 # shared hue is avoided by this entire seven-clique.
assert len(Q0)+len(Q1)-2==9  # disjoint unions of the two pair palettes
F|=join([A],V-{A})
assert len(F)==142 and F==es(z['target'])
J={e(u,v) for u,v in it.combinations(B,2) if join(B[u],B[v])<=F}
assert F==set.union(*(K(U)for U in B.values()))|set().union(*(join(B[u],B[v])for u,v in J))
assert all(sum(len(B[u])for u in C)<=8 for k in range(1,12) for C in it.combinations(B,k) if K(C)<=J)
E=es(z['edges']);assert len(E)==125 and E<=F and len(F-E)==17 and F-E==es(z['missing']) and join([A],V-{A})<=E
assert K([9,10,11,12,13,14,15,25])<=E
P=[es(z['edges_part1']),es(z['edges_part2'])];assert not P[0]&P[1] and P[0]|P[1]==E and list(map(len,P))==[62,63]
for W,R in zip(P,z['rotations'],strict=True):planar(n,W,R)
for key,U,bound in [('nine',E,8),('colouring10',F,10)]:
 c=z[key];assert len(c)==n and set(c)==set(range(bound)) and all(c[u]!=c[v]for u,v in U)
print('Exact 10 for the labelled 26/142 target: two rank-seven palette-intersection bounds and a ten-word.')
print('The actual 26/125 two-page drawing is exactly eight-chromatic and has every apex spoke; target geometry is UNKNOWN.')
