"""Independent finite K7 outerplane check and explicit K7-edge positive control."""
from itertools import combinations, permutations
K=tuple(combinations(range(7),2))
def crossing(order,E):
 p={x:i for i,x in enumerate(order)}
 for i,(u,v) in enumerate(E):
  a,b=sorted((p[u],p[v]))
  for j,(w,x) in enumerate(E[i+1:],i+1):
   if len({u,v,w,x})!=4:continue
   if ((a<p[w]<b)!=(a<p[x]<b)):yield i,j
def solve(E,A,B):
 # A crossing forbids both colours 0; B crossing forbids both colours 1.
 # Literal 2*i denotes edge i is in first page, 2*i+1 second.
 n=2*len(E);P=[[]for _ in range(n)];Q=[[]for _ in range(n)]
 for p,H in enumerate((A,B)):
  for i,j in H:
   a,b=2*i+p,2*j+p
   for u,v in ((a,b^1),(b,a^1)):P[u].append(v);Q[v].append(u)
 seen=set();out=[]
 def f(u):
  seen.add(u)
  for v in P[u]:
   if v not in seen:f(v)
  out.append(u)
 for u in range(n):
  if u not in seen:f(u)
 S={}
 def g(u,z):
  S[u]=z
  for v in Q[u]:
   if v not in S:g(v,z)
 for i,u in enumerate(reversed(out)):
  if u not in S:g(u,i)
 if any(S[u]==S[u^1]for u in range(0,n,2)):return None
 X=[int(S[2*i]<S[2*i+1])for i in range(len(E))]
 assert not any(X[i]==X[j]==0 for i,j in A) and not any(X[i]==X[j]==1 for i,j in B)
 return X
def study(E):
 O=tuple(range(7));A=tuple(crossing(O,E));n=0
 for B in permutations(O[1:]):
  if B[0]>B[-1]:continue
  n+=1
  C=tuple(crossing((0,*B),E));X=solve(E,A,C)
  if X is not None:return n,(O,(0,*B)),[[e for e,k in zip(E,X)if k==i]for i in range(2)]
 return n,None,None
if __name__=='__main__':
 n,O,P=study(K);assert n==360 and O is None
 # The missing edge is deliberately a diagonal of the fixed page-0 order;
 # we display any order that certifies a bipartition of the 20 edges.
 n,O,P=study(tuple(p for p in K if p!=(0,3)));assert P is not None
 assert set(P[0])|set(P[1])==set(K)-{(0,3)} and not set(P[0])&set(P[1])
 assert all(not list(crossing(q,p))for q,p in zip(O,P))
 print('K7 not bi-outerplanar: all 360 pairs of cyclic orders checked.')
 print('K7 minus edge is bi-outerplanar:',O,P)
