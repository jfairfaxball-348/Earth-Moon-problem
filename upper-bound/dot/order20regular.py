# Exploratory exact SAT/CEGAR for remaining regular claw-free K7-free order-20 F.
# Q=complement F is 10-regular, K4-free, co-claw-free, triangle-dominating.
# Each F−T has a 7-critical spanning graph, hence Gallai forest on degree-6 vertices.
# Requires python-sat. No UNSAT result is claimed without a replayable proof.
import itertools as it, time, sys, json, os
from functools import lru_cache
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
N=20;ALL=(1<<N)-1
def bits(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x^=y
def model_case(sizes,limit):
 start=time.monotonic()
 pool=IDPool()
 E={(i,j):pool.id((i,j)) for i in range(N) for j in range(i+1,N)}
 def v(i,j):return E[min(i,j),max(i,j)]
 cls=[]
 def add(c):cls.append(c)
 A=[[],[],[]];B=[[],[],[]];nxt=3
 for i,t in enumerate(sizes):
  A[i]=list(range(nxt,nxt+t));nxt+=t
  B[i]=list(range(nxt,nxt+t+1));nxt+=t+1
 assert nxt==20
 for i,j in it.combinations(range(3),2):add([v(i,j)])
 for i in range(3):
  for x in A[i]:
   for j in range(3):add([v(x,j) if i==j else -v(x,j)])
  for x in B[i]:
   for j in range(3):add([-v(x,j) if i==j else v(x,j)])
  for x in A[i]:
   for y in B[i]:add([v(x,y)])
  for x,y in it.combinations(B[i],2):add([-v(x,y)])
 for i in range(N):
  cls.extend(CardEnc.equals(lits=[v(i,j) for j in range(N) if j!=i],bound=11,vpool=pool,encoding=EncType.seqcounter).clauses)
 for W in it.combinations(range(N),4):
  add([-v(i,j) for i,j in it.combinations(W,2)])
  for z in W:
   T=[i for i in W if i!=z]
   add([-v(i,j) for i,j in it.combinations(T,2)]+[v(z,i) for i in T])
 # no independent set of size seven in Q (no K7 in F)
 for W in it.combinations(range(N),7):add([v(i,j) for i,j in it.combinations(W,2)])
 # Symmetry: within a type sort vertices by the count of neighbours to the
 # opposite-type A/B group of another fixed index; counts are invariant under
 # permutations within target groups. Use unary threshold sort for each type.
 for group in A+B:
  if len(group)<2:continue
  target=next((G for G in A+B if G and G is not group),None)
  if target is None:continue
  # Fix no symmetry here, to simplify proof/replay.
 tag=''.join(map(str,sizes))
 solver=Solver(name='cadical195',bootstrap_with=cls)
 colors=0;cuts=0;models=0
 def comps(S,f):
  out=[]
  while S:
   R=S&-S;old=0
   while R!=old:
    old=R
    for i in bits(old):R|=f[i]&S
   out.append(R);S^=R
  return out
 def gallai(S,f):
  if S.bit_count()<=2:return True
  cs=comps(S,f)
  if len(cs)>1:return all(gallai(c,f) for c in cs)
  for i in bits(S):
   cs=comps(S^(1<<i),f)
   if len(cs)>1:return all(gallai(c|(1<<i),f) for c in cs)
  ds=[(f[i]&S).bit_count() for i in bits(S)]
  return all(d==len(ds)-1 for d in ds) or (len(ds)%2==1 and all(d==2 for d in ds))
 def clique_partition(q):
  cliques=[[] for _ in range(N)]
  for i in range(N):
   cliques[i].append(1<<i)
   for j in bits(q[i]):
    cliques[i].append((1<<i)|(1<<j))
    for k in bits(q[i]&q[j]):
     if k>j:cliques[i].append((1<<i)|(1<<j)|(1<<k))
   cliques[i].sort(key=int.bit_count,reverse=True)
  @lru_cache(None)
  def cover(S,k):
   if not S:return ()
   if k==0 or S.bit_count()>3*k:return None
   # choose vertex with minimum available triple/pair options
   i=min(bits(S),key=lambda i:sum((c&S)==c and S.bit_count()-c.bit_count()<=3*(k-1) for c in cliques[i]))
   for c in cliques[i]:
    if c&S==c and (S^c).bit_count()<=3*(k-1):
     rest=cover(S^c,k-1)
     if rest is not None:return (c,)+rest
   return None
  return cover(ALL,7)
 def record(cl):solver.add_clause(cl);cls.append(cl)
 while time.monotonic()-start<limit:
  # Solve in conflict-budget chunks, to enforce time limit
  solver.conf_budget(30000)
  res=solver.solve_limited()
  if res is None:continue
  if not res:
   print(tag,'UNSAT (uncertified)',models,'Gallai cuts',cuts,'color cuts',colors,'time',round(time.monotonic()-start,1),flush=True)
   with open('/tmp/order20regular_'+tag+'.cnf','w') as out:
    out.write(f'p cnf {pool.top} {len(cls)}\n')
    for cl in cls:out.write(' '.join(map(str,cl))+' 0\n')
   solver.delete();return
  models+=1
  model=set(solver.get_model());q=[0]*N
  for (i,j),x in E.items():
   if x in model:q[i]|=1<<j;q[j]|=1<<i
  f=[ALL^q[i]^(1<<i) for i in range(N)]
  # Every triangle T of Q gives min-degree-6 set A in 7-critical F−T.
  # Add one minimal induced non-Gallai witness at a time.
  found=False
  for i,j,k in it.combinations(range(N),3):
   if not (q[i]>>j&1 and q[i]>>k&1 and q[j]>>k&1):continue
   T=(1<<i)|(1<<j)|(1<<k)
   S=sum(1<<x for x in bits(ALL^T) if (q[x]&T).bit_count()==1)
   assert S.bit_count()==7
   if gallai(S,f):continue
   changed=True
   while changed:
    changed=False
    for x in bits(S):
     if not gallai(S^(1<<x),f):S^=1<<x;changed=True;break
   cut=[-v(i,j),-v(i,k),-v(j,k)]
   for x in bits(S):
    for t in (i,j,k):cut.append(-v(x,t) if q[x]>>t&1 else v(x,t))
   for x,y in it.combinations(bits(S),2):cut.append(-v(x,y) if q[x]>>y&1 else v(x,y))
   record(cut);cuts+=1;found=True;break
  if not found:
   P=clique_partition(q)
   if P is None:
    print(tag,'NON-7-COLOURABLE candidate',q,flush=True)
    with open('/tmp/order20regular_candidate_'+tag+'.json','w') as out:json.dump(q,out)
    solver.delete();return
   record([-v(i,j) for S in P for i,j in it.combinations(bits(S),2)]);colors+=1
  if models%1000==0:print(tag,'models',models,'Gallai cuts',cuts,'color cuts',colors,'seconds',round(time.monotonic()-start,1),flush=True)
 print(tag,'UNKNOWN',models,'Gallai cuts',cuts,'color cuts',colors,'time',round(time.monotonic()-start,1),flush=True)
 with open('/tmp/order20regular_'+tag+'.cnf','w') as out:
  out.write(f'p cnf {pool.top} {len(cls)}\n')
  for cl in cls:out.write(' '.join(map(str,cl))+' 0\n')
 solver.delete()
if __name__=='__main__':
 model_case(tuple(map(int,sys.argv[1])),int(sys.argv[2]))
