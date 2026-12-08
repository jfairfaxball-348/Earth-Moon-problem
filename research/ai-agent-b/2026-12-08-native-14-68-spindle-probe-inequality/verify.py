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

z=json.loads(Path(__file__).with_name('actual-14-68.json').read_text());n=z['n']
P=list(map(es,[z['edges_part1'],z['edges_part2']]));E=es(z['edges'])
assert n==14 and len(E)==68 and E==P[0]|P[1] and not P[0]&P[1]
for Q,R in zip(P,z['rotations'],strict=True):planar(n,Q,R)
w=z['nine'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
H=set(range(4,14));A=set(range(4,7));D=set(range(7,14))
G=(K({7,8,9,10})-{(7,8)})|(K({7,11,12,13})-{(7,11)})|{(8,11)}
F=K(A)|G|{e(u,v)for u,v in it.product(A,D)}
assert E&K(H)==es(z['body'])==F and E&K(range(4))=={(0,1),(0,2),(1,2)}
assert all({e(0,v),e(1,v)}<=E and len({e(2,v),e(3,v)}&E)==1 for v in H)
# Three colours would force 7=8 in the first diamond and
# 7=11 in the second. The true bridge 8-11 forbids this.
# A joins a K3, so the body needs seven. Added adjacent probes
# make the whole graph nine-chromatic. Matching output ports
# would leave the whole body just six hues, since 0,1,2 is a triangle.
print('Verified 14/68, page sizes',list(map(len,P)),', exact nine, forced output inequality')
