import itertools as I,json,sys,time
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
from pysat.solvers import Solver
from collections import Counter
E=[p for p in I.combinations(range(9),2) if p[0]<5]
def cases():
 P=[]
 for a in I.permutations(range(5)):
  for b in I.permutations(range(6,9)):
   p=a+(5,)+b;P.append([E.index(tuple(sorted((p[i],p[j])))) for i,j in E])
 for r in range(5):
  S={sum(1<<i for i in R) for R in I.combinations(range(len(E)),r)}
  while S:
   R=min(S);rr=[i for i in range(len(E)) if R>>i&1]
   orb={sum(1<<pe[i] for i in rr) for pe in P}
   S-=orb
   yield r,R
def graph(R):
 a=[0]*6;m=[0]*9
 for k,(v,w) in enumerate(E):
  if R>>k&1:m[v]+=1;m[w]+=1
  elif w<=5:a[v]|=1<<w;a[w]|=1<<v
 f=m[:5]+[min(5,2+m[5])] # guarantee one colour at t* by explicit recolour if needed
 return a,f,m
def findcolor(a,L):
 C=[-1]*6
 def rec(U):
  if not U:return C[:]
  v=-1;av=0;k=7
  for i in range(6):
   if U>>i&1:
    L0=L[i]
    for j in range(6):
     if a[i]>>j&1 and C[j]>=0:L0&=~(1<<C[j])
    if not L0:return None
    if L0.bit_count()<k:v,av,k=i,L0,L0.bit_count()
  while av:
   b=av&-av;av-=b;C[v]=b.bit_length()-1
   x=rec(U^(1<<v))
   if x is not None:return x
  C[v]=-1;return None
 return rec(63)
def solve_case(R):
 a,f,m=graph(R);C=CNF();V=IDPool(start_from=37)
 def v(i,c):return 6*i+c+1
 for i,k in enumerate(f):C.extend(CardEnc.equals([v(i,c) for c in range(6)],bound=k,vpool=V,encoding=EncType.seqcounter).clauses)
 row=max(range(6),key=lambda i:min(f[i],6-f[i]))
 for c in range(6):C.append([v(row,c) if c<f[row] else -v(row,c)])
 seen=set()
 with Solver(name='cadical195',bootstrap_with=C.clauses) as s:
  while True:
   if not s.solve():return dict(status='ALL_COLOURABLE',parts=sorted(seen),fixedrow=row,f=f)
   M=set(s.get_model());L=[sum(1<<c for c in range(6) if v(i,c) not in M) for i in range(6)]
   col=findcolor(a,L)
   if col is None:return dict(status='BAD_LISTS',parts=sorted(seen),fixedrow=row,f=f,L=L)
   d={};part=tuple(d.setdefault(c,len(d)) for c in col)
   assert part not in seen;seen.add(part)
   for P in I.permutations(range(6),len(d)):
    if P[part[row]]>=f[row]:s.add_clause([v(i,P[part[i]]) for i in range(6)])
if __name__=='__main__':
 C=list(cases());print('cases',len(C),Counter(r for r,R in C),file=sys.stderr,flush=True)
 lo,hi=map(int,sys.argv[1:3])
 for i,(r,R) in enumerate(C):
  if not lo<=i<hi:continue
  d=solve_case(R);d.update(i=i,r=r,R=R);print(json.dumps(d),flush=True)
