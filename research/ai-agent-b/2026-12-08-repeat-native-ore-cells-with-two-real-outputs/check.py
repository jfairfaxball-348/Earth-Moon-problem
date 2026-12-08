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
 n=z['n'];Q=edges(z['edges']);x=z['q'];P=[edges(z['edges_part1']),edges(z['edges_part2'])];S=z['repeats']
 assert not P[0]&P[1] and P[0]|P[1]==Q
 for E,W in zip(P,z['rotations'],strict=True):rotation(n,E,W)
 word(n,Q,z['colouring9'],9)
 k=S[0]['original_n'];V=set(range(k));assert k==77
 E=[W&K(V)for W in P];assert sum(map(len,E))==408
 pending=set.union(*(edges(s['real_future_gaps'])for s in z['arms']))
 for s in S:
  j=s['real_page'];u,v=s['root'],s['singleton'];assert edge(u,v) in pending and list(edge(u,v))==s['incoming']
  W=set(s['vertices']);assert W==set(range(len(V),len(V)+8)) and s['original_n']==len(V)
  A=list(map(edges,s['added_pages']));assert sum(map(len,A))==42 and not A[0]&A[1]
  gap=edges(s['outgoing']);assert len(gap)==2 and len(set(it.chain.from_iterable(gap)))==4
  assert E[j] >= {edge(x,u)}
  L={y for y in W if edge(u,y)in A[j]};R={y for y in W if edge(v,y)in A[1-j]}
  assert L|R==W and L and R and not L&R
  C=A[0]|A[1]
  assert C==K(W)-gap|{edge(x,y)for y in W}|{edge(u,w)for w in L}|{edge(v,w)for w in R}
  assert {edge(x,y)for y in W}<=A[j]
  assert A[j]-K(W)=={edge(x,y)for y in W}|{edge(u,y)for y in L} and A[1-j]-K(W)=={edge(v,y)for y in R}
  E=[F|G for F,G in zip(E,A,strict=True)];pending.remove(edge(u,v));pending|=gap;V|=W
 assert E==P and pending==edges(z['open_holes'])
 print(n,len(Q),list(map(len,P)),'actual repeats',len(S),'literal open body gaps',len(pending))

if __name__=="__main__":
 for F in sys.argv[1:]:check(json.loads(Path(F).read_text()))
