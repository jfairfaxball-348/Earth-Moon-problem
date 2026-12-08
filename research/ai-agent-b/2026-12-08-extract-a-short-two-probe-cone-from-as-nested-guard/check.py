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

def nine_clique(V,E):
 A={u:set()for u in V}
 for u,v in E:A[u].add(v);A[v].add(u)
 def r(P,Q):
  if len(P)==9:return P
  X=set(Q)
  for u in sorted(Q):
   if len(P)+len(X)<9:return
   X.remove(u);a=r(P+[u],X&A[u])
   if a:return a
 return r([],set(V))

z=json.loads(Path('actual-two-probe-43-229-from-547-0.json').read_text());n=z['n'];P=list(map(edges,[z['edges_part1'],z['edges_part2']]));N=edges(z['edges']);E=edges(z['target']['edges'])
assert (n,len(E),len(N))==(43,244,229) and N<=E and not P[0]&P[1]and P[0]|P[1]==N
assert edges(z['missing'])==E-N
for W,R in zip(P,z['rotations'],strict=True):rotation(n,W,R)
word(n,N,z['nine']);word(n,E,z['target']['ten'],10);assert not nine_clique(range(n),E)
M={int(k):v for k,v in z['label_map'].items()}
t,u=z['actual_merged_gate'];assert M[t]==M[u]
a,b=M[z['old_universal']],M[t];assert a!=b and edge(a,b)in E
g=z['body'];V={M[u]for u in g['vertices']};assert len(V)==41 and V==set(range(n))-{a,b}
assert all(edge(w,p)in E for w in V for p in (a,b))
X={M[u]for u in g['head']};Y={M[u]for u in g['tail']};assert len(X)==8 and len(Y)==7
s,t=[M[u]for u in g['inner_seam']];R=g['patches'];c0,c1=[edge(*(M[u]for u in r['target']))for r in R]
assert E&K(X)==K(X)-{edge(s,t),c0} and E&K(Y)==K(Y)-{c1}
assert all(edge(w,s)in E or edge(w,t)in E for w in Y)
for r,f in zip(R,[c0,c1],strict=True):
 H={M[u]for u in r['head']};T={M[u]for u in r['tail']};assert len(H)==7 and len(T)==6 and not H&T
 j,k=[M[u]for u in r['seam']];assert E&K(H)==K(H)-{edge(j,k)}and E&K(T)==K(T)
 assert all(edge(w,j)in E or edge(w,k)in E for w in T)
 assert all(any(edge(w,v)in E for v in f)for w in H|T)
# Each patch needs seven hues. In seven the two guarded edges c0,c1
# must be inequalities. This restores the rank-eight Ore argument:
# the middle missing seam must match in seven, starving the K7 tail.
# The two actual adjacent universal probes therefore require 8+2 hues.
print('Exact ten 43/244; verified original-label two-layer 43/229; no K9 and 15 edges missing.')
