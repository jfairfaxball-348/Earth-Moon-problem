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

z=json.loads(Path(__file__).with_name('actual-27-141.json').read_text())
n=z['n'];F=es(z['frame']);Z=es(z['target']);G=es(z['edges'])
assert n==27 and len(F)==59 and len(Z)==148 and len(G)==141
assert F<=G<=Z and Z-G==es(z['missing'])
P=list(map(es,[z['edges_part1'],z['edges_part2']]));assert not P[0]&P[1] and P[0]|P[1]==G
for W,R in zip(P,z['rotations'],strict=True):planar(n,W,R)
for w,E,k in [(z['nine'],G,9),(z['colouring10'],Z,10)]:
 assert len(w)==n and all(0<=u<k for u in w) and all(w[u]!=w[v]for u,v in E)
A={3,4,5,6,10};B={7,8,9,11}
assert F&K(range(3))=={(0,1)}
assert {v for v in A|B if e(0,v)not in F}=={7,8} and (7,8) in F
S0={3,4,5,6,7,10,11};S1={3,4,5,6,8,9,10}
assert K(S0)<=F and K(S1)<=F and all(e(u,v)in F for u,v in it.product((1,2),A|B))
# If the frame ports are all distinct at most one of 7,8
# uses 0's hue; one genuine K7 then avoids all three hues.
assert len(z['donors'])==1
d=z['donors'][0];L,R=map(set,(d['head'],d['tail']));u,v=d['removed'];C=set(d['split'])
assert d['mode']=='Ore' and len(L)==9 and len(R)==8 and not L&R and {u,v}<=L and C<R and C
Y=(K(L)-{e(u,v)})|K(R)|{e(u if w in C else v,w)for w in R}
D=L|R
assert Y==es(d['body']) and Y<=Z and D&set(range(12))=={6,11} and (6,11) in F
assert all(e(w,2)in Z or {e(w,0),e(w,1)}<=Z for w in D)
# In eight colours the deleted edge forces u=v; the K8
# tail would then avoid that hue and is impossible. In nine,
# the frame forces 2 to match 0 or 1, denying that hue to all D.
def cliques(U,k):
 if k==0:return True
 while len(U)>=k:
  v=min(U);U=U-{v}
  if cliques({u for u in U if e(u,v)in Z},k-1):return True
 return False
assert not cliques(set(range(n)),9)
print('Verified exact ten 27/148 with two true seams; native 27/141, and 7 undrawn target edges.')
