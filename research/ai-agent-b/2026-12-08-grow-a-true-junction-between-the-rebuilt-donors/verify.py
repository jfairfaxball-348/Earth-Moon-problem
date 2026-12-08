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

p=Path(__file__).resolve().parent
z=json.loads((p/'actual-47-253.json').read_text());a=json.loads((p/'A-48-265-source.json').read_text())
n=z['n'];P=list(map(es,[z['edges_part1'],z['edges_part2']]));F=es(z['edges']);E=es(z['target'])
assert n==47 and len(E)==263 and len(F)==253 and not P[0]&P[1] and P[0]|P[1]==F
assert F<=E and es(z['missing'])==E-F
for W,R in zip(P,z['rotations'],strict=True):planar(n,W,R)
for w,Q,k in [(z['nine'],F,9),(z['colouring10'],E,10)]:
 assert len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in Q)
M={int(v):w for v,w in z['renaming'].items()};old=es(a['edges'])
assert set(M)==set(range(48)) and set(M.values())==set(range(n)) and len(old)==265
assert all(M[u]!=M[v]for u,v in old) and E=={e(M[u],M[v])for u,v in old}
assert z['merges']==[[40,23]] and M[40]==M[23]==39
T=[]
for U in a['parts']:
 R={M[u]for u in U}-{39}
 S={v for u,v in E if u in R and v not in R}|{u for u,v in E if v in R and u not in R}
 assert K({2,3,39})<=E and {2,3,39}<=S
 T.append(S)
assert T==[{0,2,3,39},{1,2,3,39}]
def cliques(U,k):
 if k==0:return True
 while len(U)>=k:
  v=min(U);U=U-{v}
  if cliques({u for u in U if e(u,v)in E},k-1):return True
 return False
assert not cliques(set(range(n)),9)
print('Verified 47/253 drawing, exact 47/263 quotient, both separator triangles and proper nine/ten words.')
# The new junction is outside the old frame. Check the literal compact-shell
# premises on the donor testing frame labels 1 and 2.
R={M[u]for u in a['parts'][1]}|{3}
assert R&set(range(12))=={3}
assert cliques(R,8)
assert {u for u,v in E if u<12 and u not in R and v in R and v>=12}=={1,2}
assert all({e(w,1),e(w,2)}&E for w in R)
