"""Check complete-graph chord covers of two empty disks for all relative orders."""
import collections,itertools as I

def cross(p,e,f):
 if set(e)&set(f):return False
 a,b=sorted(p[x] for x in e);c,d=sorted(p[x] for x in f)
 return a<c<b<d or c<a<d<b

def cover(n,O):
 E=tuple(I.combinations(range(n),2));m=len(E);P={v:i for i,v in enumerate(O)}
 D=[[] for _ in range(2*m)]
 for i,j in I.combinations(range(m),2):
  if cross(range(n),E[i],E[j]):
   D[2*i].append(2*j+1);D[2*j].append(2*i+1)
  if cross(P,E[i],E[j]):
   D[2*i+1].append(2*j);D[2*j+1].append(2*i)
 def reach(i):
  U={i};W=[i]
  while W:
   for j in D[W.pop()]:
    if j not in U:U.add(j);W.append(j)
  return U
 return all(2*i+1 not in reach(2*i) or 2*i not in reach(2*i+1) for i in range(m))
def check():
 R=[]
 for n in range(3,8):
  C=collections.Counter()
  for O in I.permutations(range(1,n)):
   if O[0]>O[-1]:continue
   C[cover(n,(0,*O))]+=1
  R.append((n,C[True],C[False]))
  if n<=4:assert not C[False]
  if n>=5:assert not cover(n,tuple(range(n)))
 print(R)
if __name__=='__main__':check()
