"""Rebuild abstract exact-ten soft-port assemblies and replay their qualified geometry screens."""
import json,sys
from itertools import combinations, product
from pathlib import Path
import networkx as nx
def generate(F):
 s=F['copies'];J={tuple(row)for row in F['bridges']};n=7*s+3
 assert all(0<=i<j<s and 0<=k<3 for i,j,k in J)
 assert all(any(z[i]==z[j]==k for i,j,k in J)for z in product(range(3),repeat=s))
 # All comparisons are monochromatic at an equal-port choice in their lane.
 E=set(combinations(range(3),2))
 for b in range(s):
  U=[0,1,2]+list(range(3+7*b,10+7*b))
  E|=set(combinations(U,2))-{(i,3+7*b+i)for i in range(3)}
 X=lambda b,k:3+7*b+k
 F0={(X(i,k),X(j,k))for i,j,k in J};E|=F0
 for k in range(2,s+1):
  for V in combinations(range(s),k):
   assert sum(i in V and j in V for i,j,p in J)<=3*k+3
 # Give both port ends unequal hues, using at most seven non-anchor colours.
 w=list(range(3))+[-1]*(n-3)
 for b in range(s):
  for k in range(3):
   u=X(b,k);bad={w[v]for v in range(n)if (min(u,v),max(u,v))in E}
   w[u]=min(set(range(3,10))-bad)
 for b in range(s):
  free=sorted(set(range(3,10))-{w[X(b,p)]for p in range(3)})
  assert len(free)==4
  for c,z in enumerate(free):w[X(b,3+c)]=z
 assert set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in E)
 # A clique meeting two modules has at most one output per copy, all in the same lane.
 assert len(E)<=6*n-12
 return dict(n=n,edges=sorted(E),word10=w,status="ABSTRACT",maps={'anchors':[0,1,2],'bridges':sorted(J),'copies':s})
def read(p):return json.loads(Path(p).read_text())
def interface(T,W):
 s=W['copies'];J=W['bridges'];n=3+3*s
 E=set(combinations(range(3),2))|{(a,3+3*i+p)for i in range(s)for p in range(3)for a in range(3)if a!=p}|{(3+3*i+p,3+3*j+p)for i,j,p in J}
 P=[set(map(tuple,p))for p in T['pages']]
 assert P[0]|P[1]==E and not P[0]&P[1] and len(E)==len(T['edges'])
 for R,p in zip(T['rot'],P):
  G=nx.PlanarEmbedding();G.set_data(dict(enumerate(R)));G.check_structure()
  assert {tuple(sorted(e))for e in G.edges}==p
 print('Partial interface only:',n,len(E),list(map(len,P)))
if __name__=='__main__':
 A=read(sys.argv[1]);B=read(sys.argv[2]);T=read(sys.argv[3])
 X=generate(A);Y=generate(B)
 assert X['n']==45 and len(X['edges'])==258 and Y['n']==52 and len(Y['edges'])==300
 # Six-copy obstruction: completely triangle-free connected lane 2 has a K3,3.
 J={tuple(a)for a in A['bridges']};U={0,1,5};V={2,3,4}
 assert {(i,j)for i,j,p in J if p==2}=={tuple(sorted((i,j)))for i in U for j in V}
 for p in (0,1):
  assert {(i,j)for i,j,k in J if k==p}==set(combinations(sorted(U),2))|set(combinations(sorted(V),2))
 interface(T,B)
 for n,z in [(45,X),(52,Y)]:
  if n==45:z['status']='STRUCTURALLY_CLOSED'
  if len(sys.argv)>4:json.dump(z,open(f'abstract-soft-{n}.json','w'),separators=(',',':'))
 print('Exact ten at 45/258 (closed by triangular face support) and 52/300 (whole split unevaluated).')
