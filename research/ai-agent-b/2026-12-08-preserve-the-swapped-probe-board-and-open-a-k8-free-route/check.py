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


def cliques(E,V,k):
 G={v:set()for v in V}
 for u,v in E:G[u].add(v);G[v].add(u)
 def rec(P,X):
  if k==len(P):return P
  A=set(X)
  for v in sorted(X):
   if len(A)+len(P)<k:return
   A.remove(v)
   W=rec(P+[v],A&G[v])
   if W:return W
 return rec([],set(V))

def literal(q,keys):
 n=q['n'];E=edges(q['edges']);P=list(map(edges,keys))
 assert E==P[0]|P[1] and not P[0]&P[1]
 for W,R in zip(P,q['rotations'],strict=True):rotation(n,W,R)
 word(n,E,q['nine']);return E

def ore(E,head,mid,leaf):
 D=set(head+mid+leaf)
 assert len(D)==len(head)+len(mid)+len(leaf)
 assert E&K(head)==K(head)-{edge(*head[:2])}
 assert E&K(mid)==K(mid)-{edge(*mid[:2])}
 assert K(leaf)<=E
 assert all(sum(edge(v,u)in E for u in head[:2])>=1 for v in mid+leaf)
 assert all(sum(edge(v,u)in E for u in mid[:2])>=1 for v in leaf)

a=json.loads(Path('preserving-A-54-286-to-298.json').read_text())
b=a['native'];N=literal(b,b['pages']);E=edges(a['edges']);n=a['n']
assert (n,len(N),len(E))==(54,286,298)and N<=E and set(a['missing'][0])<=set(range(n))
assert edges(a['missing'])==E-N;word(n,E,a['ten'],10)
assert not cliques(E,range(n),9)
F=K(range(10))-{(0,2),(0,4),(1,3),(1,5)}
assert F<=N
for x in a['arms']:
 p=x['probe'];X,Y,Z=x['head'],x['mid'],x['leaf'];P=(2,4)if p==0 else (3,5)
 assert (len(X),len(Y),len(Z))==(9,8,7)
 ore(E,X,Y,Z)
 for u in set(X+Y+Z):
  assert edge(p,u)in E or edges(it.product(P,[u]))<=E
assert len(b['cross'])==8 and edges(b['cross'])<=N
# Chooser yields one match, the rank-nine arm needs all nine hues,
# and every arm vertex is covered conditionally in that matching branch.
print('A original native 54/286 retained completely; exact ten 54/298, no K9, all eight cross contacts.')

def local(E):
 X=list(range(4,10));Y=list(range(10,15));C=list(range(4))
 F=K(C)-{(0,2),(1,3)}
 assert E&K(C)==F and E&K(X)==K(X)-{(4,5)}and K(Y)<=E
 assert edges(it.product(C,X+Y))<=E
 assert all(sum(edge(u,v)in E for u in [4,5])==1 for v in Y)
 assert len(E)==77
 # If only five donor hues are used, the two missing-edge head ends
 # match; then the leaf K5 has at most four hues. Thus the body needs
 # six hues. At most three are left on port C4 in nine.

x=json.loads(Path('K8-free-selector-15-75.json').read_text())
Q=literal(x,[x['edges_part1'],x['edges_part2']]);S=edges(x['full_selector'])
assert len(Q)==75 and Q<=S;local(S)
assert not cliques(S,range(15),8)

z=json.loads(Path('actual-69-361.json').read_text());n=z['n']
N=literal(z,[z['edges_part1'],z['edges_part2']]);E=edges(z['full']);assert (n,len(N),len(E))==(69,361,389)and N<=E
word(n,E,z['colouring10'],10);assert not cliques(E,range(n),8)
R0=set();G=[]
for m,V in z['used']:
 assert len(set(m))==15;F=edges(V);local(F);R0|=edges((m[u],m[v])for u,v in F);G.append(m)
assert len(G)==5
assert G[0][0]==G[1][0]==G[2][0]and G[0][1]==G[3][0]==G[4][0]
assert G[1][1]==G[2][1]and G[3][1]==G[4][1]
C=z['clause'];assert C==[[0,1,0,0],[0,2,0,0],[1,2,1,1],[0,3,1,0],[0,4,1,0],[3,4,1,1]]
X=edges((G[i][2+a],G[j][2+b])for i,j,a,b in C)
assert E==R0|X
# If central chooses its type 0, the first two auxiliaries are forced
# to type 1 by the central edges, then their type-1 edge contradicts.
# If central chooses its type 1, the other wing gives the same argument.
print('K8-free exact ten 69/389; five actual partial selectors give native 69/361.')
