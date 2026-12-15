"""Use a distinct anchor for every connected component of every comparison lane."""
import json,sys,networkx as nx
from itertools import combinations,product
from pathlib import Path
D=json.load(open('soft-obstruction.json' if len(sys.argv)==1 else sys.argv[1]));s=D['copies'];J=[tuple(row)for row in D['bridges']]
def e(a,b):return tuple(sorted((a,b)))
assert all(any(z[i]==z[j]==p for i,j,p in J)for z in product(range(3),repeat=s))
A=[[-1]*3 for _ in range(s)];names=[];t=0
for p in range(3):
 H=nx.Graph();H.add_nodes_from(range(s));H.add_edges_from((i,j)for i,j,q in J if p==q)
 for K in sorted(map(sorted,nx.connected_components(H))):
  for i in K:A[i][p]=t
  names.append(p);t+=1
E=set()
for i,U in enumerate(A):
 W=list(range(t+7*i,t+7*i+7));E|={e(u,v)for u,v in combinations(U+W,2)}-{e(U[p],W[p])for p in range(3)}
F={e(t+7*i+p,t+7*j+p)for i,j,p in J};E|=F
n=t+7*s
assert n>=7*s+3
w=names+[-1]*(7*s)
for i in range(s):
 for p in range(3):
  x=t+7*i+p
  B={w[y]for y in range(n)if e(x,y)in E}
  w[x]=min(set(range(3,10))-B)
 for j,c in enumerate(sorted(set(range(3,10))-set(w[t+7*i:t+7*i+3]))):
  w[t+7*i+3+j]=c
assert all(w[u]!=w[v]for u,v in E)
N=nx.Graph();N.add_nodes_from(range(n));N.add_edges_from(E)
print(n,len(E),'slack',6*n-12-len(E),'maxclique',max(map(len,nx.find_cliques(N))),flush=True)
print('anchors',A,'triangleless bridges',[q for q in sorted(F)if not set(N[q[0]])&set(N[q[1]])],flush=True)
X=dict(n=n,edges=sorted(E),word10=w,status='ABSTRACT',anchors=A,local=[[t+7*i+j for j in range(7)]for i in range(s)],bridges=sorted(F),comparisons=J)
json.dump(X,open(f'distributed-{n}.json','w'),separators=(',',':'))
