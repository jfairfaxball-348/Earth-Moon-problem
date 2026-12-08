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

def kcolour(V,E,k,pair=None):
 V=sorted(V)
 if pair:
  x,y=sorted(pair);assert edge(x,y)not in E
  E=edges((x if u==y else u,x if v==y else v)for u,v in E);V.remove(y)
 N={u:set()for u in V}
 for u,v in E:N[u].add(v);N[v].add(u)
 B={u:0 for u in V}
 # Degree and forbidden-hue priority, trying only one unused hue.
 def rec(T,used):
  if not T:return True
  v=max(T,key=lambda u:(B[u].bit_count(),len(N[u]&T),len(N[u]),-u));b=B[v]
  for c in range(min(k,used+1)):
   m=1<<c
   if b&m:continue
   Q={u for u in N[v]&T if not B[u]&m}
   for u in Q:B[u]|=m
   if rec(T-{v},max(used,c+1)):return True
   for u in Q:B[u]^=m
  return False
 return rec(set(V),0)


def check(z):
 n=z['n'];E=edges(z['edges']);V=set(range(n));P=[edges(z['edges_part1']),edges(z['edges_part2'])];F=z['frame']
 assert n==28 and len(E)==145 and not P[0]&P[1] and E==P[0]|P[1]
 T=list(map(edges,F['pages']));U=set(range(10))
 assert F['n']==10 and len(T[0]|T[1])==41 and all(P0&K(U)==T0 for P0,T0 in zip(P,T))
 for a,b,X,J in F['cuts']:
  Y=U-set(X)
  assert J and J==[i for i,Q in enumerate(T)if b not in component(Y,Q&K(Y),a)]
 for Q,H in zip(T,F['rotations'],strict=True):rotation(10,Q,H)
 for Q,H in zip(P,z['rotations'],strict=True):rotation(n,Q,H)
 O=[Q.copy()for Q in T]
 for i,arm in enumerate(z['arms']):
  p,s=arm['used_anchors'];q=arm['actual_port'];L=arm['actual_body_heads'];W=set(L)-{p,s}
  assert q==5+i and {p,s}<=set(F['anchors'][i])
  j,k=arm['selected'];assert j!=k and edge(p,s)in T[j] and edge(p,q)in T[k]
  A=list(map(edges,arm['physical_add']));assert {edge(s,u)for u in W}<=A[j] and {edge(q,u)for u in W}<=A[k]
  assert not A[0]&A[1] and sum(map(len,A))==52
  C,R=L[:6],L[6:];H=K(C)|edges(zip(R,R[1:]+R[:1]))|{edge(u,v)for u,v in it.product(C,R)}
  assert H-(E&K(L))==edges(arm['real_head_gaps']) and len(H-(E&K(L)))==6
  for k in (0,1):O[k]|=A[k]
 assert O==P
 word(n,E,z['nine'],9)
 print('Native 28/145',list(map(len,P)),': both actual heads and all four original frame cuts.')
if __name__=="__main__":
 for f in sys.argv[1:]:check(json.loads(Path(f).read_text()))
