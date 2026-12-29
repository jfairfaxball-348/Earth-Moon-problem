import itertools as I, json,sys,time
from pysat.formula import CNF,IDPool
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
from collections import Counter
U=range(5);T=range(5,9);E=[p for p in I.combinations(range(9),2) if p[0]<5]
def cases():
 P=[]
 for a in I.permutations(U):
  for b in I.permutations(T):
   p=a+b;P.append(([E.index(tuple(sorted((p[i],p[j])))) for i,j in E],p))
 for r in range(4):
  h=9
  S={(sum(1<<i for i in R),sum(1<<j for j in H)) for R in I.combinations(range(len(E)),r) for H in I.combinations(range(9),h) if any(j>=5 for j in H)}
  while S:
   R,H=min(S);rr=[i for i in range(len(E)) if R>>i&1];hh=[i for i in range(9) if H>>i&1]
   orbit={(sum(1<<pe[i] for i in rr),sum(1<<p[i] for i in hh)) for pe,p in P}
   S-=orbit
   yield r,R,H
def lists_case(R,H):
 a=[0]*9;m=[0]*9
 for k,(v,w) in enumerate(E):
  if R>>k&1:m[v]+=1;m[w]+=1
  else:a[v]|=1<<w;a[w]|=1<<v
 f=[min(7,(H>>v&1)+m[v]+(2 if v>=5 else -1)) for v in range(9)]
 if max(f)==6:f[f.index(6)]=5
 return a,f
def findcolor(a,L):
 C=[-1]*9
 def rec(U):
  if not U:return C[:]
  v=-1;av=0;k=8
  for i in range(9):
   if U>>i&1:
    L0=L[i]
    for j in range(9):
     if a[i]>>j&1 and C[j]>=0:L0&=~(1<<C[j])
    if not L0:return None
    if L0.bit_count()<k:v,av,k=i,L0,L0.bit_count()
  while av:
   b=av&-av;av-=b;C[v]=b.bit_length()-1
   x=rec(U^(1<<v))
   if x is not None:return x
  C[v]=-1;return None
 return rec(511)
def solve_case(R,H,limit=5000):
 a,f=lists_case(R,H)
 if max(f)>=7:return dict(status='EMPTY_LIST',f=f)
 cnf=CNF();V=IDPool(start_from=64)
 def v(i,c):return 7*i+c+1
 for i,k in enumerate(f):
  cnf.extend(CardEnc.equals([v(i,c) for c in range(7)],bound=k,vpool=V,encoding=EncType.seqcounter).clauses)
 # force first row's forbidden colours to be initial segment by relabelling
 i=max(range(9),key=lambda i: min(f[i],7-f[i]))
 for c in range(7):cnf.append([v(i,c) if c<f[i] else -v(i,c)])
 seen=set();perm=list(I.permutations(range(7)))
 # each discovered colour-class partition gives all permutations (one clause per coloring)
 with Solver(name='cadical195',bootstrap_with=cnf.clauses) as s:
  for _ in range(limit):
   if not s.solve():return dict(status='ALL_COLOURABLE',partitions=len(seen),parts=sorted(seen),fixedrow=i,f=f)
   M=set(s.get_model());L=[sum(1<<c for c in range(7) if v(i,c) not in M) for i in range(9)]
   col=findcolor(a,L)
   if col is None:return dict(status='BAD_LISTS',f=f,L=L,partitions=len(seen),parts=sorted(seen),fixedrow=i)
   d={};part=tuple(d.setdefault(c,len(d)) for c in col)
   assert part not in seen;seen.add(part)
   k=len(d)
   for P in I.permutations(range(7),k):
    # clauses inconsistent with fixed row unnecessary
    if P[part[i]]<f[i]:continue
    s.add_clause([v(w,P[part[w]]) for w in range(9)])
 return dict(status='LIMIT',partitions=len(seen),f=f)
if __name__=='__main__':
 C=list(cases());print('cases',len(C),Counter(r for r,R,H in C),file=sys.stderr,flush=True)
 start,end=map(int,sys.argv[1:3])
 for i,(r,R,H) in enumerate(C):
  if not start<=i<end:continue
  t=time.monotonic();d=solve_case(R,H);d.update(i=i,r=r,R=R,H=H,time=time.monotonic()-t)
  print(json.dumps(d),flush=True)
  print(i,r,d['status'],d.get('partitions'),d['time'],file=sys.stderr,flush=True)
