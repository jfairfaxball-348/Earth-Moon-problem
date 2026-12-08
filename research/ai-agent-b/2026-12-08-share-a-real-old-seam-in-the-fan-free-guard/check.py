"""Independent standard-library replay of labelled planar rotations and colour equalities."""
import itertools as it,json,sys
from pathlib import Path

def edge(u,v):return tuple(sorted((u,v)))
def edges(U):return {edge(*f)for f in U}
def K(V):return set(it.combinations(sorted(V),2))
def component(V,E,x):
 N={u:set()for u in V}
 for u,v in E:
  assert u in N and v in N
  N[u].add(v);N[v].add(u)
 S={x};Q=[x]
 while Q:
  for y in N[Q.pop()]-S:S.add(y);Q.append(y)
 return S

def rotation(n,E,R):
 assert len(R)==n
 D={(i,j)for i,W in enumerate(R)for j in W}
 assert len(D)==2*len(E) and edges(D)==E
 assert all(0<=i<n and 0<=j<n and i!=j and (j,i) in D for i,j in D)
 assert len(D)==sum(map(len,R))
 F=sum(not W for W in R)
 while D:
  u,v=start=min(D)
  while (u,v)in D:
   D.remove((u,v));C=R[v];u,v=v,C[(C.index(u)+1)%len(C)]
  assert (u,v)==start;F+=1
 U=set(range(n));c=0
 while U:
  U-=component(range(n),E,min(U));c+=1
 assert n-len(E)+F==2*c

def word(n,E,w,k=9):
 assert len(w)==n and all(w[u] in range(k)for u in range(n))
 assert all(w[u]!=w[v]for u,v in E)


def no_nine(E,n):
 A={u:set()for u in range(n)}
 for u,v in E:A[u].add(v);A[v].add(u)
 def q(d,X):
  if d==9:return True
  Y=set(X)
  for v in sorted(X):
   if d+len(Y)<9:return False
   Y.remove(v)
   if q(d+1,Y&A[v]):return True
  return False
 return not q(0,set(A))

z=json.loads(Path('actual-35-184-to-188.json').read_text());n=z['n'];P=list(map(edges,[z['edges_part1'],z['edges_part2']]));N=edges(z['edges']);E=edges(z['target']['edges'])
assert (n,len(N),len(E))==(35,184,188) and N<=E and N==P[0]|P[1] and not P[0]&P[1]
assert edges(z['missing'])==E-N
for W,R in zip(P,z['rotations'],strict=True):rotation(n,W,R)
word(n,N,z['nine']);word(n,E,z['target']['ten'],10);assert no_nine(E,n)
C=list(range(7));R=list(range(7,12));F=K(C)|edges(it.product(C,R))|edges(zip(R,R[1:]+R[:1]))
assert E&K(range(12))==N&K(range(12))==F-{(0,1),(0,11)}
M={int(u):v for u,v in z['new_guard_actual_map'].items()};X=[M[u]for u in range(9)];Y=[M[u]for u in range(10,18)];Z=[M[u]for u in range(18,25)];D=set(X+Y+Z)
assert len(D)==24 and D&set(range(12))=={6} and M[0]==6 and M[9]==0
assert E&K(X)==K(X)-{edge(*X[:2])}
assert E&K(Y)==K(Y)-{edge(*Y[:2])}and K(Z)<=E
assert all(any(edge(v,u)in E for u in X[:2])for v in Y+Z)
assert all(any(edge(v,u)in E for u in Y[:2])for v in Z)
assert all(edge(0,v)in E or {edge(1,v),edge(11,v)}<=E for v in D)
# K8-e + split K7 requires eight; its seam with K9-e then gives
# nine. An old coincidence 0=1 or 0=11 denies one hue to all of D.
# Both old inequalities follow, recovering the ten-chromatic
# K7 joined to an odd pentagon.
print('Exact ten 35/188, K9-free, literal 35/184 layers with four missing edges, actual old seam label 6.')
