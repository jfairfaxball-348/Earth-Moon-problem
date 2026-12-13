"""Check the literal structure, colour proof and scoped private-surface obstruction."""
from itertools import combinations, product
from pathlib import Path
import json
L=Path(__file__).resolve().parent
def edge(u,v):
 assert u!=v
 return tuple(sorted((u,v)))
def one(d):
 k=d['k'];assert 3<=k<=4
 X=[tuple(z)for z in d['cross']];Y=[tuple(z)for z in d['local']]
 assert len(X)==len(set(X))and len(Y)==len(set(Y))
 assert len(set(i for i,_,_ in Y))==len(Y)
 assert all(0<=i<j<k and a in (0,1)and b in (0,1)for i,a,j,b in X)
 assert all(0<=i<k and a in (0,1)and h in (0,1)for i,a,h in Y)
 # If a nine-word existed, pick one shared hue and endpoint per arm.
 # Each of the recorded 4^k choices violates a genuine added edge.
 seen=0
 for W in product(tuple(product((0,1),repeat=2)),repeat=k):
  seen+=1
  assert (any(W[i]==(x,h)for i,x,h in Y)or
          any(W[i][0]==x and W[j][0]==y and W[i][1]==W[j][1]for i,x,j,y in X))
 assert seen==4**k
 E={(0,1)};W=[0,1]+[None]*(10*k);T=[]
 for i in range(k):
  u,v=2+10*i,3+10*i;T.append((u,v))
  R=range(4+10*i,12+10*i);Q=list(R)[3:]
  E|={edge(a,b)for a,b in combinations(list(R)[:3],2)}
  E|={edge(a,b)for a,b in product(list(R)[:3],Q)}
  E|={edge(a,b)for a,b in zip(Q,Q[1:]+Q[:1])}
  E|={(u,v)}|{edge(a,b)for a,b in product([0,1,u,v],R)}
  W[u],W[v]=2+2*i,3+2*i
  C=[a for a in range(2,10)if a not in (W[u],W[v])]
  for j,x in zip(list(R)[:3],C):W[j]=x
  for j,c in zip(Q,[C[3],C[4],C[3],C[4],C[5]]):W[j]=c
 E|={edge(T[i][a],T[j][b])for i,a,j,b in X}
 E|={edge(h,T[i][a])for i,a,h in Y}
 assert all(W[u]!=W[v]for u,v in E)
 n=2+10*k;assert len(E)==1+56*k+len(X)+len(Y)
 assert len(E)<=6*n-12
 # The hypotheses and conclusion of the README's geometric lemma:
 # same centre edge, rank-six stock bank, at most one taboo per arm.
 assert len(X)+len(Y)>3*k
 print(n,len(E),'exact ten; private-surface inequality excludes two layers')
def main():
 D=json.loads((L/'abstract-shapes.json').read_text())
 assert D
 for d in D:one(d)
if __name__=='__main__':main()
