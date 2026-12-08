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


def joinpent(V,W,k):
 U=set(V);assert len(U)==k+5 and W<=K(U)
 D={v for v in U if sum(v in f for f in W)==len(U)-1};Q=U-D
 assert len(D)==k
 P=W&K(Q);assert all(sum(v in f for f in P)==2 for v in Q)and component(Q,P,min(Q))==Q
 return k+3

def check(z):
 n=z['n'];E=edges(z['edges']);p=z['native'];P=list(map(edges,[p['edges_part1'],p['edges_part2']]));F=edges(p['edges'])
 assert p['n']==n and F==P[0]|P[1] and not P[0]&P[1]
 for W,R in zip(P,p['rotations'],strict=True):rotation(n,W,R)
 word(n,F,p['nine']);word(n,E,z['ten'],10)
 G=K(range(10))-{(0,2),(0,4),(1,3),(1,5)}
 assert E&K(range(10))==F&K(range(10))==G
 assert edges(z['missing'])==E-F and edges(z['not_in_exact'])==F-E
 for q,k in zip(z['rank_records'],(0,1),strict=True):
  D=set(q['donor']);Z=q['rank'];C=set(Z['core']);W=edges(q['expected']);H=set(q['escapes']);assert len(H)==2 and H<=D
  assert not k in D and 1-k in D
  assert W<=E and C<=D
  seams={edge(*r)for A,r in Z['chains']}
  assert joinpent(C,(W&K(C))|seams,6)==9
  assert all(r not in W for r in seams)
  for V,(a,b) in Z['chains']:
   assert set(V)<=D and joinpent(V,W&K(V),5)==8
   assert all(sum(edge(u,v)in W for v in (a,b))==1 for u in V)
  assert D==C|{u for V,Q in Z['chains']for u in V}
  assert edges((k,u)for u in D-H)<=E
  ports=(2,4)if k==0 else(3,5)
  assert edges(it.product(ports,H))==edges(q['cross'])<=F&E
 print(f'Exact ten {n}/{len(E)}; native {n}/{len(F)} retains all eight cross edges, {len(E-F)} exact edges still missing; {len(F-E)} native-only edges.')
if __name__=='__main__':
 for f in sys.argv[1:]:check(json.loads(Path(f).read_text()))
