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
 n=z['n'];V=set(range(n));E=edges(z['edges']);P=[edges(z['edges_part1']),edges(z['edges_part2'])]
 R=z.get('rotations',z.get('actual_rotations'));assert R is not None
 assert P[0]|P[1]==E and not P[0]&P[1] and all(0<=u<v<n for u,v in E)
 for W,S in zip(P,R,strict=True):rotation(n,W,S)
 word(n,E,z['nine'])
 if 'guard'in z:
  p,q=z['guard'],z['shared'];x,y=z['tips'];B=V-{p,x,y}
  assert q in B and edge(x,y)not in E and {edge(p,u)for u in B}<=E
  assert all(sum(edge(u,v) in E for v in (x,y))==1 for u in B)
  for W,S in zip(P,z['after_p_and_q_actual_left_components'],strict=True):
   H=V-{p,q};C=component(H,W&K(H),x);assert set(S)==C and y not in C
  assert not kcolour(V,E,9,(x,y))
  print(n,len(E),'literal doubly quiet conditional inequality',list(map(len,P)))
 if 'physical_filled'in z:
  F=edges(z['physical_filled']);B=edges(z['base_edges']);assert E-F==B and not F&B
  a,b=set(it.chain.from_iterable(z['starter_unremoved'])),{z['pole'],z['same_old_label']}
  assert E&K(a)==edges(z['starts']) and edges(z['holes'])==edges(z['starter_unremoved'])-E
  P0=[edges(z['parent_edges_part1']),edges(z['parent_edges_part2'])]
  assert P0[0]|P0[1]==B and all(U<=W for U,W in zip(P0,P,strict=True))
  assert set(map(tuple,z['holes']))=={(u,v)for u,v,_ in z['actual_hole_separation']}
  for u,v,S in z['actual_hole_separation']:
   assert S==[i for i,P1 in enumerate(P) if v not in component(a-b,P1&K(a-b),u)]
  print(n,len(E),'native old pairs filled',sorted(F),list(map(len,P)))
 if 'fixed_source_edges' in z:
  A=list(map(edges,z['initial_pages']));F=edges(z['fixed_source_edges']);assert A[0]|A[1]==F and not A[0]&A[1]
  for B,C in zip(A,z['initial_rotations'],strict=True): rotation(n,B,C)
  for (f,i,j),D in zip(z['transferred_edges'],z['intermediate_rotations'],strict=True):
   f=tuple(f);assert i!=j and f in A[i] and f not in A[j] and len(A[i])==3*n-6 and len(A[j])==3*n-7
   A[i].remove(f);A[j].add(f)
   for B,C in zip(A,D,strict=True):rotation(n,B,C)
  b=tuple(z['extra']);assert b not in F and E==F|{b};A[0 if len(A[0])<len(A[1])else 1].add(b)
  assert P==A and list(map(len,P))==[3*n-6]*2
 if 'conditional_blocked'in z:
  H=edges(z['holes']);Q=edges(z['conditional_blocked']);L={edge(*f)for f in z['conditional_live'] if f}
  assert Q|L==H and not Q&L
  for f in H:assert kcolour(V,E,9,f)==(f in L)
  print(n,len(E),'literal hole equalities ruled out',sorted(Q),list(map(len,P)))
 if z.get('complete_extension'):
  x,y=z['branch_pair']
  if z['mode']!='repeat':assert not kcolour(V,E,9,(x,y))
  M=edges(z['parent_edges']);G=edges(z['added_edges'])
  opts=[edges(w)for w in z['opts']];assert M|G<=E and all(len(o&E)==1 for o in opts) and E-(M|G)==set.union(*(o&E for o in opts))
  print(n,len(E),'completed original collar',z['mode'],list(map(len,P)))

if __name__=='__main__':
 for F in sys.argv[1:]:check(json.loads(Path(F).read_text()))
