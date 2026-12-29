#!/usr/bin/env python3
# Global list-colouring CEGAR for unique K7; exact fixed E, hC.
import itertools as I,sys,time,json,random,os
from pysat.solvers import Solver
from pysat.formula import CNF,IDPool
from pysat.card import CardEnc,EncType
import networkx as nx
N=16;T=(0,1,2);P=[(4+2*i,5+2*i)for i in range(6)]
def run(EE,hC,limit=500):
 start=time.monotonic();V=IDPool();E={p:V.id(('e',p))for p in I.combinations(range(N),2)}
 F=[[V.id(('f',i,c))for c in range(7)]for i in range(N)]
 low=[V.id(('low',i))for i in range(N)];C=CNF()
 def exact(L,k):C.extend(CardEnc.equals(L,k,vpool=V,encoding=EncType.seqcounter).clauses)
 def atmost(L,k):C.extend(CardEnc.atmost(L,k,vpool=V,encoding=EncType.seqcounter).clauses)
 for c in range(7):C.extend(CardEnc.atleast([F[i][c]for i in range(N)],1,vpool=V,encoding=EncType.seqcounter).clauses);atmost([F[i][c]for i in range(N)],2)
 exact(sum(F,[]),7+hC);ell=177-2*EE+hC;
 for i,x in enumerate(low):C.append([x if i<ell else -x])
 heavy=[]
 for i in range(N):
  z=V.id();heavy.append(z)
  # If all five C-neighbours present, heavy must be true.
  for J in I.combinations(range(7),5):C.append([z]+[-F[i][j]for j in J])
 atmost(heavy,1)
 for i in range(N):
  atmost(F[i],5)
  exact([x for p,x in E.items()if i in p]+[-x for x in F[i]]+[-low[i]],15)
 for U in I.combinations(range(N),7):C.append([E[p]for p in I.combinations(U,2)])
 # All K7s in F disjoint; a second K7 meeting clique C is forbidden.
 for k in range(2,7):
  for U in I.combinations(range(N),k):
   core=[E[p]for p in I.combinations(U,2)]
   for J in I.combinations(range(7),7-k):C.append(core+[-F[u][j]for u in U for j in J])
 for U in I.combinations(range(N),4):
  es=list(I.combinations(U,2));base=[-low[u]for u in U]
  for e in es:C.append(base+[-E[p]if p==e else E[p]for p in es])
  for e,f in I.combinations(es,2):
   if set(e)&set(f):continue
   C.append(base+[-E[p]if p in(e,f)else E[p]for p in es])
 def leq(X,Y):
  # lex X <= Y with prefix equality.
  prev=V.id();C.append([prev])
  for x,y in zip(X,Y):
   C.append([-prev,-x,y]);z=V.id()
   C.extend([[-z,prev],[-z,-x,y],[-z,x,-y],[-prev,-x,-y,z],[-prev,x,y,z]]);prev=z
 # Every vertex deletion of F is 7-colourable (with C palette fixed on remaining C vertices).
 # Add witness assignments, independent for each deletion. This is a necessary condition,
 # and a substantial strengthening over arbitrary uncolourable-list search.
 for deleted in range(N+7):
  U=[u for u in range(N)if u!=deleted]
  X={u:[V.id()for c in range(7)]for u in U}
  for u in U:
   C.append(X[u]);atmost(X[u],1)
   for c in range(7):
    if deleted!=N+c:C.append([-X[u][c],-F[u][c]])
  for u,v in I.combinations(U,2):
   for c in range(7):C.append([-X[u][c],-X[v][c],E[u,v]])
 # Low graph canonicalized separately, high vertices interchangeable.
 for u in range(ell,N-1):leq(F[u],F[u+1])
 for c in range(6):leq([F[u][c]for u in range(N)],[F[u][c+1]for u in range(N)])
 good={};av={};tight={};coll={}
 def gv(U):
  U=tuple(U)
  if U in good:return good[U]
  A=[]
  for c in range(7):
   z=V.id();A.append(z)
   for u in U:add([-z,-F[u][c]])
   add([z]+[F[u][c]for u in U])
  av[U]=A;e=[E[p]for p in I.combinations(U,2)];g=V.id();good[U]=g
  for x in e:add([-g,x])
  add([-g]+A)
  for x in A:add([-x]+[-y for y in e]+[g])
  return g
 def tv(U,c):
  gv(U)
  if(U,c)in tight:return tight[U,c]
  z=V.id();tight[U,c]=z;L=[av[U][c]]+[-av[U][i]for i in range(7)if i!=c]
  for x in L:add([-z,x])
  add([z]+[-x for x in L]);return z
 def cv(U,W):
  U,W=sorted((U,W))
  if(U,W)in coll:return coll[U,W]
  Z=[]
  for c in range(7):
   a,b=tv(U,c),tv(W,c);z=V.id();Z.append(z)
   add([-z,a]);add([-z,b]);add([z,-a,-b])
  z=V.id();coll[U,W]=z
  for x in Z:add([-x,z])
  add([-z]+Z);return z
 def cut(parts):
  # A partition into <=7 classes is always colourable if all common lists
  # nonempty and no two singleton lists equal; each palette colour appears
  # as forbidden in at most two vertices globally.
  add([-gv(g)for g in parts]+[cv(a,b)for a,b in I.combinations(parts,2)])
 add=C.append
 print('build',EE,hC,C.nv,len(C.clauses),time.monotonic()-start,flush=True)
 seen=set();done=set()
 os.makedirs('/tmp/u23gallai_critical_resume',exist_ok=True)
 path='/tmp/u23gallai_critical_resume/%d-%d.jsonl'%(EE,hC)
 def decode(g):
  n=ord(g[0])-63;a=[0]*n
  for k,(i,j)in enumerate((i,j)for j in range(1,n)for i in range(j)):
   if (ord(g[1+k//6])-63)>>(5-k%6)&1:a[i]|=1<<j;a[j]|=1<<i
  return a
 graphs=[x.strip()for x in open('/tmp/gallaiforests/all%d.g6'%ell)if x.strip()]
 def feasible(a):
  eL=sum(x.bit_count()for x in a)//2;h=N-ell
  minimum=sum(max(0,7-x.bit_count()-h)for x in a);maximum=sum(min(5,7-x.bit_count())for x in a)
  for cL in range(minimum,min(7+hC,maximum)+1):
   cross=7*ell-2*eL-cL;twoEH=8*h-(7+hC-cL)-cross
   if 0<=cross<=ell*h and 0<=twoEH<=h*(h-1)and twoEH%2==0:return True
  return False
 graphs=[g for g in graphs if feasible(decode(g))]
 graphs.sort(key=lambda g:(sum(a.bit_count()for a in decode(g)),g))
 print('feasible low graphs',len(graphs),'order',ell,flush=True)
 with Solver(name='cadical195',bootstrap_with=C.clauses)as s:
  add=s.add_clause
  if os.path.exists(path):
   for line in open(path):
    rec=json.loads(line)
    if 'done'in rec:done.add(rec['done'])
    else:
     for P0 in rec['p']:
      p=tuple(tuple(x)for x in P0);seen.add(p);cut(p)
  print('resumed',len(seen),'partitions,',len(done),'done',flush=True)
  with open(path,'a',buffering=1)as log:
   niter=0
   for name in graphs:
    if name in done:continue
    a=decode(name)
    assumptions=[-E[u,v]if a[u]>>v&1 else E[u,v] for u,v in I.combinations(range(ell),2)]
    while niter<limit:
     if not s.solve(assumptions=assumptions):
      done.add(name);log.write(json.dumps({'done':name})+'\n')
      print('done',name,len(done),'of',len(graphs),'parts',len(seen),'iterations',niter,'seconds',time.monotonic()-start,flush=True);break
     niter+=1;M=set(s.get_model());G={p for p,e in E.items()if e in M}
     A=[0]*N
     for u,v in E:
      if (u,v)not in G:A[u]|=1<<v;A[v]|=1<<u
     L=[sum(1<<c for c in range(7)if F[u][c]not in M)for u in range(N)]
     col=[-1]*N;found=set();nodes=[0]
     def dfs(S):
      if len(found)>=40 or(nodes[0]>100000 and found):return
      nodes[0]+=1
      if not S:
       P0=tuple(sorted(tuple(i for i in range(N)if col[i]==c)for c in set(col)))
       found.add(P0);return
      v=-1;k=8;best=0
      for i in range(N):
       if S>>i&1:
        av0=L[i]
        for j,c in enumerate(col):
         if c>=0 and A[i]>>j&1:av0&=~(1<<c)
        if not av0:return
        if av0.bit_count()<k:v=i;k=av0.bit_count();best=av0
      while best and len(found)<40:
       b=best&-best;best^=b;col[v]=b.bit_length()-1;dfs(S^(1<<v))
      col[v]=-1
     dfs((1<<N)-1)
     if not found:
      print(json.dumps(dict(status='BAD_MODEL',E=EE,hC=hC,low_graph=name,Q=sorted(G),lists=L,iterations=niter,parts=len(seen),seconds=time.monotonic()-start)),flush=True);return
     assert not seen&found
     log.write(json.dumps({'p':sorted(found)})+'\n')
     for p in sorted(found):cut(p)
     seen|=found
     if niter%10==0:print('iter',niter,'current',name,'done',len(done),'parts',len(seen),'seconds',time.monotonic()-start,flush=True)
    if niter>=limit:break
   print(json.dumps(dict(status='UNSAT'if len(done)==len(graphs)else'LIMIT',E=EE,hC=hC,iterations=niter,done=len(done),graphs=len(graphs),parts=len(seen),seconds=time.monotonic()-start)),flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
