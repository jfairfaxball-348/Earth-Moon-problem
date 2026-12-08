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
 n,p,x,r=[z[k]for k in ("n","p","q","root")];V=list(range(n));W=set(range(59,n));C=sorted(W|{p});Z=sorted(W|{p,r});Q=edges(z["edges"]);old=list(map(edges,z["source_pages"]));P=[edges(z[f"edges_part{i}"])for i in (1,2)]
 assert n==68 and len(Q)==358 and len(old[0]|old[1])==306
 assert not P[0]&P[1] and P[0]|P[1]==Q and all(U<=W0 for U,W0 in zip(old,P))
 assert edge(p,r)in old[0] and edge(p,x)in old[1] and edge(r,x)not in Q
 A,B=map(edges,z["actual_outside_support"]);assert not A&B and len(A)==len(B)==17
 assert P[0]-old[0]==A|{edge(r,u)for u in W} and P[1]-old[1]==B|{edge(x,u)for u in W}
 L,F=C[:5],C[5:];K0=K(L)|{edge(u,v)for u,v in it.product(L,F)}|edges(zip(F,F[1:]+F[:1]));H=edges(z["valid_role_cuts"])
 assert len(H)==6 and K0-(A|B)==H and A|B<=K0
 for U,R in zip(P,z["rotations"],strict=True):rotation(n,U,R)
 word(n,Q,z["colouring9"],9)
 print(n,len(Q),list(map(len,P)),"actual reserve",r,"six original body cuts",sorted(H))

if __name__=="__main__":
 for F in sys.argv[1:]:check(json.loads(Path(F).read_text()))
