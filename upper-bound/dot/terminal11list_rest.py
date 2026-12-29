import itertools as I,json,sys,glob,collections,time
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
import networkx as nx
N=11
def decode(s):
 a=[0]*N
 for k,(i,j)in enumerate((i,j)for j in range(1,N)for i in range(j)):
  if (ord(s[1+k//6])-63)>>(5-k%6)&1:a[i]|=1<<j;a[j]|=1<<i
 return a
def listcolor(a,L):
 C=[-1]*N
 def rec(S):
  if not S:return C[:]
  v=-1;k=8
  for i in range(N):
   if S>>i&1:
    A=L[i]
    for j,c in enumerate(C):
     if c>=0 and a[i]>>j&1:A&=~(1<<c)
    if not A:return None
    if A.bit_count()<k:v=i;k=A.bit_count();best=A
  while best:
   b=best&-best;best^=b;C[v]=b.bit_length()-1
   r=rec(S^(1<<v))
   if r:return r
  C[v]=-1;return None
 return rec((1<<N)-1)
def test(a,H):
 f=[7-(a[i].bit_count()-((H>>i)&1))for i in range(N)]
 cnf=CNF();V=IDPool(start_from=7*N+1)
 def b(i,c):return 7*i+c+1
 for i,k in enumerate(f):cnf.extend(CardEnc.equals([b(i,c)for c in range(7)],bound=k,vpool=V,encoding=EncType.seqcounter).clauses)
 i=max(range(N),key=lambda i:min(f[i],7-f[i]))
 for c in range(7):cnf.append([b(i,c)if c<f[i]else -b(i,c)])
 seen=set()
 with Solver(name='cadical195',bootstrap_with=cnf.clauses)as s:
  for _ in range(5000):
   if not s.solve():return 'REDUCIBLE',sorted(seen)
   M=set(s.get_model());L=[sum(1<<c for c in range(7)if b(i,c)not in M)for i in range(N)]
   x=listcolor(a,L)
   if not x:return 'BAD',L
   d={};p=tuple(d.setdefault(c,len(d))for c in x);assert p not in seen;seen.add(p)
   for P in I.permutations(range(7),len(d)):
    if P[p[i]]>=f[i]:s.add_clause([b(v,P[p[v]])for v in range(N)])
 return 'LIMIT',len(seen)



def do(q):
 g,H=q;D=decode(g);A=[((1<<N)-1)^D[i]^(1<<i)for i in range(N)];status,data=test(A,H);return dict(g=g,H=H,status=status,data=data)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor,as_completed
 jobs=set()
 for f in glob.glob('/tmp/terminal11runs/*.txt'):
  for l in open(f):
   t=l.split();jobs.update((t[0],int(x))for p in t[2:]for x in p.split(':'))
 seen={(d['g'],d['H'])for l in open('/tmp/terminal11list.jsonl')for d in [json.loads(l)]}
 jobs-=seen
 with ProcessPoolExecutor(max_workers=6)as p:
  fs=[p.submit(do,j)for j in jobs]
  for f in as_completed(fs):print(json.dumps(f.result()),flush=True)
