import itertools as I,json,sys
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
import networkx as nx
from collections import Counter
N=int(sys.argv[1]) if len(sys.argv)>1 else 8
def all_D():
 # Unlabelled graphs maxdeg<=2 are disjoint unions of paths and cycles.
 # Component sizes 1..N, with cycles on >=3. Sort component descriptors.
 types=[(n,k)for n in range(1,N+1)for k in range(2 if n>=3 else 1)]
 def rec(n,start,chosen):
  if n==0:
   a=[0]*N;v=0
   for k,cy in chosen:
    for u in range(v,v+k-1):a[u]|=1<<(u+1);a[u+1]|=1<<u
    if cy:a[v]|=1<<(v+k-1);a[v+k-1]|=1<<v
    v+=k
   if sum(x.bit_count()for x in a):yield chosen,a
   return
  for i in range(start,len(types)):
   k,cy=types[i]
   if k<=n:yield from rec(n-k,i,chosen+[types[i]])
 yield from rec(N,0,[])
def gallai(a,S):
 G=nx.Graph();G.add_nodes_from(i for i in range(N)if S>>i&1);G.add_edges_from((u,v)for u,v in I.combinations(G.nodes,2)if a[u]>>v&1)
 return all(len(C)*(len(C)-1)//2==G.subgraph(C).number_of_edges()or len(C)%2 and all(d==2 for _,d in G.subgraph(C).degree())for C in nx.biconnected_components(G))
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
for desc,D in all_D():
 a=[((1<<N)-1)^D[i]^(1<<i)for i in range(N)]
 candidates=[]
 for H in range(1<<N):
  if any((H>>i&1)and D[i].bit_count()==2 for i in range(N)):continue
  if not gallai(a,((1<<N)-1)^H):continue
  # Each induced K5 join I2 forces high core, from direct Hall.
  ok=True
  for u,v in I.combinations(range(N),2):
   if not(D[u]>>v&1):continue
   X=a[u]&a[v]
   for S in I.combinations([i for i in range(N)if X>>i&1],5):
    if all(a[i]>>j&1 for i,j in I.combinations(S,2)) and any(not(H>>i&1)for i in S):ok=False
  if ok:candidates.append(H)
 pairs=[(x,y)for x,y in I.combinations_with_replacement(candidates,2)if all(((x>>i)&1)+((y>>i)&1)<=a[i].bit_count()-5 for i in range(N))]
 if not pairs:continue
 relevant=set(x for p in pairs for x in p)
 print('pre',desc,'cases',len(candidates),'pairs',len(pairs),'relevant',len(relevant),flush=True)
 # Only test flags appearing in a terminal pair.
 result={}
 for H in sorted(relevant):
  status,data=test(a,H);result[H]=status
  print(json.dumps(dict(desc=desc,H=H,status=status,data=data)),flush=True)
 print('surviving_pairs',desc,[p for p in pairs if result[p[0]]!='REDUCIBLE' and result[p[1]]!='REDUCIBLE'],flush=True)
