from q21types import *
from q21pair import pair_allowed
import sys,time,json
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
from pysat.solvers import Solver
N=21
def clauses(edge,types,M,local=3):
 fixed=set([(0,1)] if edge==1 else [(0,1),(1,2)])
 for i,k in enumerate(M):
  b=3+3*i
  fixed|=set(it.combinations(range(b,b+3),2))|{(r,b+j) for r in range(3) for j,c in enumerate(types[k][0]) if c>>r&1}
 def block(v):return (v-3)//3 if v>=3 else -1
 vmap={(a,b):k+1 for k,(a,b) in enumerate((a,b) for a,b in it.combinations(range(N),2) if a>=3 and block(a)!=block(b))}
 V=IDPool(start_from=len(vmap)+1)
 cnf=CNF()
 def pos(E):
  E=list(E)
  if any(p not in fixed and p not in vmap for p in E):return None
  return [vmap[p] for p in E if p in vmap]
 def neg(E):
  E=list(E)
  if any(p in fixed for p in E):return None
  return [vmap[p] for p in E if p in vmap]
 for a in range(3,N):
  n=12-sum(a in p for p in fixed)
  vs=[v for p,v in vmap.items() if a in p]
  cnf.extend(CardEnc.atleast(vs,bound=n,vpool=V,encoding=EncType.seqcounter).clauses)
  cnf.extend(CardEnc.atmost(vs,bound=n+1,vpool=V,encoding=EncType.seqcounter).clauses)
 for u in it.combinations(range(N),4):
  C=pos(it.combinations(u,2)); 
  if C is not None: cnf.append([-x for x in C])
 for Rn in [1,2]:
  for R in it.combinations(range(3),Rn):
   for keep in it.combinations(range(6),7-Rn):
    for choose in it.product(range(3),repeat=len(keep)):
     u=tuple(R)+tuple(3+3*i+k for i,k in zip(keep,choose))
     C=neg(list(it.combinations(u,2)))
     if C is not None:cnf.append(C)
 # all factors of leftover plus <=local original blocks
 for b in range(2,local+1):
  for keep in it.combinations(range(6),b):
   U=tuple(range(3))+tuple(3+3*i+k for i in keep for k in range(3))
   for part in parts(U):
    C=pos([p for t in part for p in it.combinations(sorted(t),2)])
    if C is not None:cnf.append([-x for x in C])
 return cnf,vmap,fixed
def findfactor(E):
 A=[0]*N
 for a,b in E:A[a]|=1<<b;A[b]|=1<<a
 tri=[[] for _ in range(N)]
 for a,b,c in it.combinations(range(N),3):
  if (A[a]>>b&1) and (A[a]>>c&1) and (A[b]>>c&1):
   m=(1<<a)|(1<<b)|(1<<c)
   for x in (a,b,c):tri[x].append(m)
 seen=set()
 def rec(U):
  if not U:return []
  if U in seen:return None
  z=[i for i in range(N) if U>>i&1]
  vv=min(([m for m in tri[i] if m&U==m] for i in z),key=len)
  for m in vv:
   R=rec(U^m)
   if R is not None:return [m]+R
  seen.add(U);return None
 return rec((1<<N)-1)
def run(edge,T,M,local=3,limit=10000):
 t=time.monotonic();cnf,vmap,fixed=clauses(edge,T,M,local)
 base=len(cnf.clauses);cuts=[]
 with Solver(name='cadical195',bootstrap_with=cnf.clauses) as s:
  for count in range(limit):
   ans=s.solve()
   if not ans:return dict(status='UNSAT',time=time.monotonic()-t,base=base,cuts=cuts)
   model=set(s.get_model())
   E=fixed|{p for p,v in vmap.items() if v in model}
   fact=findfactor(E)
   if fact is None:return dict(status='NO_FACTOR',time=time.monotonic()-t,base=base,cuts=cuts,edges=sorted(E))
   C=sorted(-vmap[p] for m in fact for p in it.combinations([i for i in range(N) if m>>i&1],2) if p in vmap)
   assert C
   s.add_clause(C);cuts.append(C)
 return dict(status='LIMIT',time=time.monotonic()-t,base=base,cuts=cuts)
if __name__=='__main__':
 edge=int(sys.argv[1]);start=int(sys.argv[2]);end=int(sys.argv[3]);local=int(sys.argv[4]) if len(sys.argv)>4 else 3
 T=types(edge);B=(1,1,0) if edge==1 else (1,2,1); M=[m for D in it.product(*(range(b+1) for b in B)) for m in multis(T,D)]
 for i in range(start,min(end,len(M))):
  R=run(edge,T,M[i],local);R['case']=i;R['m']=M[i];R['edge']=edge
  print(json.dumps(R),flush=True)
  print(edge,i,R['status'],R['time'],len(R['cuts']),R['base'],file=sys.stderr,flush=True)
