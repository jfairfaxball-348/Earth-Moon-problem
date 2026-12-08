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
 n=z['n'];p,x=z['p'],z['q'];E=edges(z['edges']);P=[edges(z['edges_part1']),edges(z['edges_part2'])]
 H=list(map(edges,z['parent_pages']));old=H[0]|H[1];V=set(range(68,n));A=z['arms'];r=z['actual_second_root']
 assert n==77 and len(E)==408 and len(old)==358 and P[0]|P[1]==E and not P[0]&P[1] and all(a<=b for a,b in zip(H,P,strict=True))
 assert len(A)==2 and {a['root']for a in A}==set(z['root_order']) and r==A[1]['root'] and all(edge(x,a['root'])not in E for a in A)
 assert edge(p,x)in H[1] and edge(p,r)in old
 W=z['second_private_path'];assert set(W)==V and len(W)==len(V)
 path=edges(zip(W,W[1:]));Out=edges(z['second_outer_sheet']);assert len(path)==8 and len(Out)==15 and not path&Out
 assert P[0]-H[0]==Out|{edge(r,u)for u in V} and P[1]-H[1]==path|{edge(s,u)for s,u in it.product([p,x],V)}
 L=sorted(V)[:4];R=sorted(V)[4:];F=K(L)|{edge(u,v)for u,v in it.product(L,R)}|edges(zip(R,R[1:]+R[:1]))
 assert path|Out<=F and F-(path|Out)==edges(z['second_new_cuts'])
 assert [len(a['real_future_gaps'])for a in A]==[6,8] and not set.union(*(edges(a['real_future_gaps'])for a in A))&E
 for Q,S in zip(P,z['rotations'],strict=True):rotation(n,Q,S)
 word(n,E,z['colouring9'],9)
 print(n,len(E),"native old reserve labels",[a['root']for a in A],list(map(len,P)))

if __name__=="__main__":
 for F in sys.argv[1:]:check(json.loads(Path(F).read_text()))
