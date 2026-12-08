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
 n=z['n'];E=edges(z['edges']);P=[edges(z['edges_part1']),edges(z['edges_part2'])];F=z['frame'];Z=F['anchors']
 assert n==56 and not P[0]&P[1] and P[0]|P[1]==E
 for W,R in zip(P,z['rotations'],strict=True):rotation(n,W,R)
 word(n,E,z['nine'],9)
 src=set.union(*(edges(W)for W in F['pages']))
 U=[set(a['actual_body_heads'])for a in z['arms']]
 for a in z['arms']:
  src|=set.union(*(edges(W)for W in a['physical_add']))
 assert len(src)==145 and src<=E and all(a<28 and b<28 for a,b in src)
 for j,Q in enumerate(P):
  B=edges(F['pages'][j])
  for a in z['arms']:B|=edges(a['physical_add'][j])
  assert B<=Q
 L=[edges(f['real_head_gaps'])for f in z['arms']];k=28
 for a in z['added_repeat_steps']:
  i=a['body'];q=5+i;w=a['used_actual_frame_label'];x,y=a['old'];H=edges(a['literal_added'])
  fresh=set(a['new']);new=set(a['core'])
  assert (x,y)in L[i] and (x,y)not in src and {x,y}<=U[i] and w in Z[i] and w not in U[i] and w<10
  assert fresh==set(range(k,k+7)) and new==fresh|{w} and not fresh&U[i] and H<=E
  src|=H;U[i]|=new;L[i].remove((x,y));L[i]|=edges(a['outgoing'])
  assert K(new)-src==edges(a['outgoing']) and all(edge(q,u)in src for u in new)
  assert all({edge(x,u),edge(y,u)}&src for u in new);k+=7
 assert k==n and src==E and [set(Z0) for Z0 in Z]==[W&set(range(10))for W in U]
 print(n,len(E),list(map(len,P)),'genuine four-frame overlaps in both bodies; remaining physical cut counts',list(map(len,L)))
if __name__=="__main__":
 for f in sys.argv[1:]:check(json.loads(Path(f).read_text()))
