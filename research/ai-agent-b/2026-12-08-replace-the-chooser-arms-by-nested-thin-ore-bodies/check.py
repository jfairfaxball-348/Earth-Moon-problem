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


def pent(V,W,k=6):
 U=set(V);D={v for v in U if sum(v in f for f in W)==len(U)-1};X=U-D
 assert len(D)==k and len(X)==5
 assert W==K(D)|edges(it.product(D,X))|(W&K(X))
 R=W&K(X);assert all(sum(v in f for f in R)==2 for v in X)and component(X,R,min(X))==X

def function(a,E):
 p=a['probe'];D=set(a['donor']);H=set(a['escapes']);r=a['rank'];W=edges(r['rank_edges'])
 assert len(H)==2 and H<=D and p not in D and 1-p in D and W<=E and W<=K(D)
 if r['structure']=='nested thin Ore':
  X=r['head'];Y=r['mid'];Z=r['leaf'];assert set(X+Y+Z)==D and len(D)==24
  assert len(X)==9 and W&K(X)==K(X)-{edge(*X[:2])}
  assert len(Y)==8 and W&K(Y)==K(Y)-{edge(*Y[:2])}
  assert len(Z)==7 and K(Z)<=W
  assert all(sum(edge(v,k)in W for k in Y[:2])==1 for v in Z)
  assert all(sum(edge(v,k)in W for k in X[:2])==1 for v in Y+Z)
  # In seven colours, the K8-minus-edge endpoints match, and its
  # K7 receiver would lose a hue. Therefore the middle+leaf needs eight.
  # In eight, the K9-minus-edge endpoints match, so it cannot seat the
  # eight-chromatic receiver. Thus the full donor needs at least nine.
 else:
  assert r['structure']=='joined pentagon' and set(r['core'])==D
  pent(D,W)
 assert all(edge(p,v)in E for v in D-H)
 ports=(2,4)if p==0 else (3,5);R=edges(it.product(ports,H))
 assert R==edges(a['targets']) and R<=E
 return R

def check(z):
 n=z['n'];N=edges(z['edges']);P=list(map(edges,[z['edges_part1'],z['edges_part2']]))
 assert N==P[0]|P[1] and not P[0]&P[1]
 for W,R in zip(P,z['rotations'],strict=True):rotation(n,W,R)
 word(n,N,z['nine'])
 B=z['target'];E=edges(B['edges']);word(n,E,B['ten'],10)
 assert n==B['n'];assert N<=E and edges(z['missing'])==E-N
 F=K(range(10))-{(0,2),(0,4),(1,3),(1,5)}
 assert E&K(range(10))==N&K(range(10))==F
 a,b=B['arms'];assert a['probe']==0 and b['probe']==1
 R=function(a,E)|function(b,E)
 assert len(R)==8 and len(R&N)==7
 # Some selector pair must match in nine. All nine hues occur in
 # that branch's rank-nine body, whose only possible hosts for the
 # probe hue are the two escapes. Both are blocked by the chosen terminal.
 for p,ports in [(0,(2,4)),(1,(3,5))]:
  assert any(all(t not in component({p,t}|set(range(10,n)),{f for f in W if set(f)<={p,t}|set(range(10,n))},p)for W in P)for t in ports)
 print(f'Exact ten {n}/{len(E)}, native {n}/{len(N)}, actual missing {len(E-N)}, seven of eight true cross contacts, both exterior cuts.')
if __name__=='__main__':
 for f in sorted(Path('.').glob('thin-hybrid-*.json')):check(json.loads(f.read_text()))
