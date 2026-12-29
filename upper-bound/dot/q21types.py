import itertools as it
from collections import Counter
def parts(V):
 if not V: yield ();return
 x=V[0]
 for a,b in it.combinations(V[1:],2):
  for rest in parts(tuple(i for i in V if i not in (x,a,b))):yield ((x,a,b),)+rest
def types(edge):
 R=[(0,1)] if edge==1 else [(0,1),(1,2)]
 out=[]
 for cols in it.combinations_with_replacement(range(8),3):
  deg=tuple(sum(bool(c>>i&1) for c in cols) for i in range(3))
  if max(deg)>2:continue
  E=set(R)|set(it.combinations(range(3,6),2))|{(i,3+j) for i in range(3) for j,c in enumerate(cols) if c>>i&1}
  if any(all(p in E for p in it.combinations(u,2)) for u in it.combinations(range(6),4)):continue
  if any(all(p in E for t in part for p in it.combinations(sorted(t),2)) for part in parts(tuple(range(6)))):continue
  D=tuple(2-d for d in deg)
  out.append((cols,D))
 return out
def multis(T,B,n=6,start=0,l=()):
 if n==0:
  if not any(B):yield l
  return
 for i in range(start,len(T)):
  D=T[i][1]
  if all(a<=b for a,b in zip(D,B)):
   yield from multis(T,tuple(b-a for a,b in zip(D,B)),n-1,i,l+(i,))
if __name__=='__main__':
 for edge,B in [(1,(1,1,0)),(2,(1,2,1))]:
  T=types(edge);M=list(multis(T,B))
  print(edge,len(T),len(M),Counter(T[i][1] for i in range(len(T))))
  print('zero types',[x for x in T if x[1]==(0,0,0)])
  print('first 10',M[:10])
