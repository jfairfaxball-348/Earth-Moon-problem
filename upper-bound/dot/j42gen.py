import itertools as I,json,sys
from collections import defaultdict
E=[p for p in I.combinations(range(9),2) if p[0]<5]
P=list(I.permutations(range(5)))
def canonical(A,f,t):
 n=len(f)
 keys=[(f[v], (A[v]>>5)&1 if t>=0 else 0) for v in range(5)]
 groups=defaultdict(list)
 for v,k in enumerate(keys):groups[k].append(v)
 G=[list(I.permutations(groups[k])) for k in sorted(groups)]
 best=None
 for q in I.product(*G):
  p=sum(q,())+((5,) if t>=0 else ())
  z=0
  for k,(i,j) in enumerate(I.combinations(range(n),2)):
   if A[p[i]]>>p[j]&1:z|=1<<k
  R=(tuple(f[v] for v in p),z)
  if best is None or R<best:best=R
 return best
def gen():
 C=[];D={};mapout=[]
 for i,l in enumerate(open('/tmp/j13cases42.txt')):
  r,R,H=map(int,l.split()[:3]);m=[0]*9;adj=[0]*9
  for k,(u,v) in enumerate(E):
   if R>>k&1:m[u]+=1;m[v]+=1
   else:adj[u]|=1<<v;adj[v]|=1<<u
  f=[min(6,m[u]+(H>>u&1)-1) for u in range(5)]
  row=[]
  for t in [-1,5,6,7,8]:
   if t<0:A=[adj[u]&31 for u in range(5)];ff=f[:]
   else:A=[(adj[u]&31)|((adj[u]>>t&1)<<5) for u in range(5)]+[adj[t]&31];ff=f+[min(5,1+(H>>t&1)+m[t])]
   k=canonical(A,ff,t)
   if k not in D:D[k]=len(C);C.append(k)
   row.append(D[k])
  mapout.append(row)
 json.dump(C,open('/tmp/j42listunique.json','w'));json.dump(mapout,open('/tmp/j42listmap.json','w'))
 print('original',len(mapout),'unique',len(C),'empty-U',sum(max(f[:5])>=6 for f,z in C),'absent',sum(len(f)==5 for f,z in C))
if __name__=='__main__':gen()
