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

root=Path(__file__).resolve().parent
def dihedral(V):
 T=tuple(V);return min(W[i:]+W[:i]for W in (T,T[::-1])for i in range(len(T)))
target=dihedral((2,3,4,2,6))
for a in [(4,2,6,2,3),(6,2,3,4,2)]:assert dihedral(a)==target
Z=json.loads((root/'literal-owned-seventeen-vertex-bodies.json').read_text())
assert len(Z)==3
for z in Z:
 n=17;E=es(z['edges']);P=[es(z['edges_part1']),es(z['edges_part2'])]
 assert E==P[0]|P[1]and not P[0]&P[1]
 assert all(K(S)&E for S in it.combinations(range(n),3))
 for W,R in zip(P,z['rotations'],strict=True):planar(n,W,R)
 w=z['nine'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
 assert len(z['source_labels'])==len(set(z['source_labels']))==17
 print(z['name'],n,len(E),list(map(len,P)),'certified native 9')
print('Both earlier bank profiles dihedrally identify with the excluded body.')
