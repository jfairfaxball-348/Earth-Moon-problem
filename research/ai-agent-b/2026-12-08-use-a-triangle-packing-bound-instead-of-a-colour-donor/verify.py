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

z=json.loads(Path(__file__).with_name('packing-21-103-to-113.json').read_text())
n=z['n'];V=set(range(n));F=es(z['target']);D=es(z['edges']);H=K(V)-F
assert n==21 and len(F)==113 and len(D)==103
assert H==es(z['recipe']['complement'])
M=set(z['recipe']['marked']);assert len(M)==5
assert not any(K(S)<=H for S in it.combinations(range(n),4))
assert all(len(set(S)&M)>=2 for S in it.combinations(range(n),3)if K(S)<=H)
# Each proper colour class is a clique of H, so has size at
# most three. A disjoint family of its triples consumes at
# least two different marks per triple, hence has size ≤2.
# Nine colours can cover at most 18+2=20 vertices.
def cliques(U,k):
 if not k:return True
 while len(U)>=k:
  u=min(U);U=U-{u}
  if cliques({v for v in U if e(u,v)in F},k-1):return True
 return False
assert not cliques(V,9)
P=list(map(es,[z['edges_part1'],z['edges_part2']]));assert not P[0]&P[1] and P[0]|P[1]==D
assert D<=F and es(z['missing'])==F-D
for Q,R in zip(P,z['rotations'],strict=True):planar(n,Q,R)
for W,w,k in [(F,z['colouring10'],10),(D,z['nine'],9)]:
 assert len(w)==n and all(0<=c<k for c in w)and all(w[u]!=w[v]for u,v in W)
S=set(z['forest_cut']);J=F&K(S);assert sorted(J)==[(5,6),(7,8)]
W=V-S;L={min(W)}
while True:
 B={v for u,v in F if u in L and v in W}|{u for u,v in F if v in L and u in W}|L
 if B==L:break
 L=B
assert L!=W
print('Verified 21/103 native drawing, exact 21/113 by the triangle-packing bound, and its obstructing forest cut.')
