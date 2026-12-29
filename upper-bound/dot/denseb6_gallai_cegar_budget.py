"""Fixed B,L finite exact Gallai-list CEGAR, primary exploratory. 
Bad component characterization via block palette sets; all cuts necessary for 8-critical F.
"""
import sys,os,json,itertools as it,random,time
import networkx as nx
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
B=6;L=10;C=7;N=B+L
MASK=127
def decode(n,m):
 g=nx.empty_graph(n)
 g.add_edges_from((a,b) for i,(a,b) in enumerate(it.combinations(range(n),2)) if m>>i&1)
 return g
def pop(x):return x.bit_count()
def seqblocks(gl):
 out=[]
 for cc in nx.connected_components(gl):
  sg=gl.subgraph(cc)
  blocks=[sorted(s) for s in nx.biconnected_components(sg)]
  ds=[max(dict(sg.subgraph(V).degree()).values()) for V in blocks]
  # elimination order
  rem=set(range(len(blocks)));steps=[]
  while rem:
   ct={v:sum(v in blocks[i] for i in rem) for v in cc}
   i=next(i for i in rem if sum(ct[v]>1 for v in blocks[i])<=1)
   leaf=[v for v in blocks[i] if ct[v]==1];cut=[v for v in blocks[i] if ct[v]>1]
   steps.append((i,leaf,cut[0] if cut else -1));rem.remove(i)
  out.append((sorted(cc),blocks,ds,steps))
 return out
def isbad(available,comp):
 cc,blocks,ds,steps=comp
 if not blocks:return available[cc[0]]==0
 a=available[:]
 for i,leaf,cut in steps:
  p=a[leaf[0]]
  if pop(p)!=ds[i] or any(a[v]!=p for v in leaf):return False
  if cut>=0:
   if a[cut]&p!=p:return False
   a[cut]^=p
 return True
def solve_job(bm,lm,limit=2000,seed=1,wall=120):
 start=time.monotonic()
 gb,gl=decode(B,bm),decode(L,lm); comps=seqblocks(gl)
 pool=IDPool();slv=Solver(name='cadical195')
 nclauses=0;assignmentcuts=[];cliquecuts=[]
 def add(c):
  nonlocal nclauses
  slv.add_clause(c);nclauses+=1
 def eq(v,k,guard=None):
  cs=CardEnc.equals(v,bound=k,vpool=pool,encoding=EncType.seqcounter).clauses
  for c in cs:add(([-guard] if guard else [])+c)
 def atmost(v,k,guard=None):
  for c in CardEnc.atmost(v,bound=k,vpool=pool,encoding=EncType.seqcounter).clauses:add(([-guard] if guard else [])+c)
 ce=[[pool.id(('C',a,p)) for p in range(C)]for a in range(N)]
 bl=[[pool.id(('BL',a,u)) for u in range(L)]for a in range(B)]
 for p in range(C):eq([ce[a][p] for a in range(N)],2)
 heavy=[]
 for a in range(N):
  inc=ce[a];atmost(inc,5)
  v=pool.id(('heavy',a));heavy.append(v)
  # if five C incidences, heavy=true
  for t in it.combinations(inc,5):add([-z for z in t]+[v])
  if a<B:eq(inc+bl[a],8-gb.degree(a))
  else:eq(inc+[bl[x][a-B]for x in range(B)],7-gl.degree(a-B))
 atmost(heavy,1)
 # lex sorted C columns (descending rows): prefix equality implication, plus comparator
 for p in range(C-1):
  eqprev=None
  for a in range(N-1,-1,-1):
   x,y=ce[a][p],ce[a][p+1];cl=[] if eqprev is None else [-eqprev]
   add(cl+[-x,y]);e=pool.id(('lex',p,a))
   add(cl+[-x,-y,e]);add(cl+[x,y,e])
   if eqprev is not None:add([-e,eqprev])
   add([-e,-x,y]);add([-e,x,-y]);eqprev=e
 seen=set()
 def cut(s):
  s=tuple(s)
  if s in seen:return False
  seen.add(s);i=len(assignmentcuts);assignmentcuts.append(s)
  bad=[pool.id(('bad',i,j))for j in range(len(comps))]
  add([ce[a][s[a]]for a in range(B)]+bad)
  for j,(V,blocks,ds,steps) in enumerate(comps):
   z=bad[j];ps=[[pool.id(('pal',i,j,k,p))for p in range(C)]for k in range(len(blocks))]
   for k,U in enumerate(blocks):eq(ps[k],ds[k],z)
   for u in V:
    ids=[k for k,U in enumerate(blocks)if u in U]
    for p in range(C):
     forbid=[ce[B+u][p]]+[bl[a][u]for a in range(B)if s[a]==p]
     pv=[ps[k][p]for k in ids]
     # no palette colour may occur at an outside neighbour
     for x in pv:
      for y in forbid:add([-z,-x,-y])
     # all available colours exactly accounted for / no slack
     add([-z]+pv+forbid)
     # disjoint union of palettes at cut vertex
     for x,y in it.combinations(pv,2):add([-z,-x,-y])
  return True
 # proper B color vectors, sample deterministic. Dense B limits count.
 rng=random.Random(seed+bm*1000003+lm)
 allcol=[];cc=[-1]*B
 def gen(a):
  if a==B:allcol.append(tuple(cc));return
  for p in range(C):
   if all(cc[b]!=p for b in gb[a] if b<a):cc[a]=p;gen(a+1)
 gen(0);rng.shuffle(allcol)
 # no initial cuts to avoid needless SAT, add 8 representative partitions.
 for s in allcol[:8]:cut(s)
 def find_clique(vset,nodes,need):
  if need==0:return vset
  while pop(nodes)>=need:
   bi=nodes&-nodes;v=bi.bit_length()-1;nodes^=bi
   t=find_clique(vset|bi,nodes&A[v],need-1)
   if t is not None:return t
  return None
 # full F uses index 0..6 C, then 7..12 B, then 13..22 L
 def othercliques(X,Y):
  nonlocal A
  A=[0]*23
  for a in range(C):
   for p in range(C):
    if a!=p:A[a]|=1<<p
  for a in range(N):
   for p in range(C):
    if X[a]>>p&1:A[C+a]|=1<<p;A[p]|=1<<(C+a)
  for a,b in gb.edges:A[C+a]|=1<<(C+b);A[C+b]|=1<<(C+a)
  for u,v in gl.edges:A[C+B+u]|=1<<(C+B+v);A[C+B+v]|=1<<(C+B+u)
  for u in range(L):
   for a in range(B):
    if Y[u]>>a&1:A[C+B+u]|=1<<(C+a);A[C+a]|=1<<(C+B+u)
  for a in range(C,23):
   t=find_clique(1<<a,A[a]&~(((1<<a)-1)^MASK),6) # allow all C and only later exterior
   if t is not None:
    v=[i for i in range(23)if t>>i&1];cl=[]
    for x,y in it.combinations(v,2):
     if x<C<=y:cl.append(-ce[y-C][x])
     elif C<=x<C+B<=y:cl.append(-bl[x-C][y-C-B])
    if not cl:raise RuntimeError('fixed K7')
    add(cl);cliquecuts.append(v);return True
  return False
 A=[]
 iters=0
 while iters<limit and time.monotonic()-start<wall:
  iters+=1
  slv.conf_budget(100000)
  ans=slv.solve_limited()
  if ans is None:
   ret={"status":"LIMIT_SOLVE","iters":iters,"assignments":len(assignmentcuts),"cliques":len(cliquecuts),"clauses":nclauses,"secs":round(time.monotonic()-start,3),"cuts":assignmentcuts,"k7cuts":cliquecuts};slv.delete();return ret
  if iters%50==1: print("ITER",bm,lm,iters,len(assignmentcuts),len(cliquecuts),round(time.monotonic()-start,3),file=sys.stderr,flush=True)
  if not ans:
   ret={'status':'UNSAT','iters':iters,'assignments':len(assignmentcuts),'cliques':len(cliquecuts),'clauses':nclauses,'secs':round(time.monotonic()-start,3),'cuts':assignmentcuts,'k7cuts':cliquecuts};slv.delete();return ret
  M=set(i for i in slv.get_model()if i>0)
  X=[sum(1<<p for p in range(C)if ce[a][p]in M)for a in range(N)]
  Y=[sum(1<<a for a in range(B)if bl[a][u]in M)for u in range(L)]
  if othercliques(X,Y):continue
  legal=[s for s in allcol if all(not(X[a]>>s[a]&1) for a in range(B))]
  found=0
  for s in legal:
   av=[]
   for u in range(L):
    f=X[B+u]
    for a in range(B):
     if Y[u]>>a&1:f|=1<<s[a]
    av.append(MASK^f)
   if all(not isbad(av,comp) for comp in comps):
    if cut(s):found+=1
    else:raise RuntimeError('model violated prior necessary cut')
    if found>=12:break
  if found==0:
   ret={'status':'BAD_MODEL','iters':iters,'assignments':len(assignmentcuts),'cliques':len(cliquecuts),'secs':round(time.monotonic()-start,3),'X':X,'Y':Y,'legal':len(legal),'cuts':assignmentcuts,'k7cuts':cliquecuts};slv.delete();return ret
 ret={'status':'LIMIT','iters':iters,'assignments':len(assignmentcuts),'cliques':len(cliquecuts),'clauses':nclauses,'secs':round(time.monotonic()-start,3),'cuts':assignmentcuts,'k7cuts':cliquecuts};slv.delete();return ret
if __name__=='__main__':
 jobs=[tuple(map(int,l.split()))for l in open(sys.argv[1])]
 limit=int(sys.argv[2])if len(sys.argv)>2 else 2000
 wall=int(sys.argv[3])if len(sys.argv)>3 else 120
 for bm,lm in jobs:
  res=solve_job(bm,lm,limit=limit,wall=wall)
  res.update(B=bm,L=lm);print(json.dumps(res,separators=(',',':')),flush=True)
