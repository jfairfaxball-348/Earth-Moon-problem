import itertools as I,json,sys,time
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
from pysat.solvers import Solver
def findcolor(A,L):
 n=len(A);C=[-1]*n
 def rec(U):
  if not U:return C[:]
  v=-1;best=0;d=7
  for i in range(n):
   if U>>i&1:
    B=L[i]
    for j,c in enumerate(C):
     if c>=0 and A[i]>>j&1:B&=~(1<<c)
    if not B:return None
    if B.bit_count()<d:d=B.bit_count();best=B;v=i
  while best:
   b=best&-best;best-=b;C[v]=b.bit_length()-1
   r=rec(U^(1<<v))
   if r is not None:return r
  C[v]=-1;return None
 return rec((1<<n)-1)
def solve(f,z):
 n=len(f)
 if max(f)>=6:return dict(status='EMPTY_LIST',f=f)
 A=[0]*n
 for k,(u,v) in enumerate(I.combinations(range(n),2)):
  if z>>k&1:A[u]|=1<<v;A[v]|=1<<u
 C=CNF();V=IDPool(start_from=6*n+1)
 def var(u,c):return 6*u+c+1
 for u,k in enumerate(f):C.extend(CardEnc.equals([var(u,c) for c in range(6)],bound=k,vpool=V,encoding=EncType.seqcounter).clauses)
 row=max(range(n),key=lambda i:min(f[i],6-f[i]))
 for c in range(6):C.append([var(row,c) if c<f[row] else -var(row,c)])
 seen=set()
 with Solver(name='cadical195',bootstrap_with=C.clauses) as s:
  while True:
   if not s.solve():return dict(status='ALL_COLOURABLE',parts=sorted(seen),fixedrow=row,f=f)
   M=set(s.get_model());L=[sum(1<<c for c in range(6) if var(v,c) not in M) for v in range(n)]
   r=findcolor(A,L)
   if r is None:return dict(status='BAD_LISTS',f=f,L=L,parts=sorted(seen),fixedrow=row)
   d={};p=tuple(d.setdefault(v,len(d)) for v in r);assert p not in seen;seen.add(p)
   for P in I.permutations(range(6),len(d)):
    if P[p[row]]>=f[row]:s.add_clause([var(u,P[p[u]]) for u in range(n)])
if __name__=='__main__':
 C=json.load(open('/tmp/j42listunique.json'));lo,hi=map(int,sys.argv[1:3])
 for i in range(lo,min(hi,len(C))):
  f,z=C[i];d=solve(f,z);d.update(i=i,z=z);print(json.dumps(d),flush=True)
