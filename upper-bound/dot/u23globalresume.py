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
 exact(sum(F,[]),7+hC);exact(low,177-2*EE+hC)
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
 # fixed common-colour triangle and matching structure, all existence proved.
 for u in T:C.append([-F[u][0]])
 for p in I.combinations(T,2):C.append([E[p]])
 for p in P:C.append([E[p]])
 for a,b in zip(T,T[1:]):leq(F[a],F[b])
 for a,b in P:leq(F[a],F[b])
 for (a,b),(c,d)in zip(P,P[1:]):leq(F[a]+F[b],F[c]+F[d])
 # Fix permutation of the six other palette columns; double-lex compatible.
 for c in range(1,6):leq([F[u][c]for u in range(N)],[F[u][c+1]for u in range(N)])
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
 for p in P:C.append([gv(p)])
 # Add simple local repartitions (from old pilot).
 def partitions(U,k):
  if not U:
   if k==0:yield []
   return
  if k<1 or len(U)<k:return
  a=U[0]
  for n in range(1,min(5,len(U)-k+1)+1):
   for R in I.combinations(U[1:],n-1):
    S=(a,)+R
    for D in partitions(tuple(v for v in U if v not in S),k-1):yield[S]+D
 for b in range(2):
  for B in I.combinations(P,b):
   S=T+(3,)+sum(B,());untouched=[p for p in P if p not in B]
   for D in partitions(S,b+1):cut(tuple(sorted(D+untouched)))
 print('build',EE,hC,C.nv,len(C.clauses),time.monotonic()-start,flush=True)
 seen=set();gcuts=set()
 os.makedirs('/tmp/u23global_resume',exist_ok=True)
 path='/tmp/u23global_resume/%d-%d.jsonl'%(EE,hC)
 with Solver(name='cadical195',bootstrap_with=C.clauses)as s:
  add=s.add_clause
  # Each batch stores the exact deterministic partition order; replay if resumed.
  if os.path.exists(path):
   for line in open(path):
    rec=json.loads(line)
    if 'g' in rec:
     D=tuple(rec['g']);gcuts.add(D);add(D)
    else:
     for P0 in rec['p']:
      p=tuple(tuple(x)for x in P0);seen.add(p);cut(p)
  print('resumed partitions',len(seen),'gcuts',len(gcuts),flush=True)
  with open(path,'a',buffering=1)as log:
   for it in range(limit):
    if not s.solve():
     print(json.dumps(dict(status='UNSAT',E=EE,hC=hC,iterations=it,parts=sorted(seen),gcuts=sorted(gcuts),seconds=time.monotonic()-start)),flush=True);return
    M=set(s.get_model());G={p for p,e in E.items()if e in M};H=set(range(N))-{i for i,x in enumerate(low)if x in M}
    Lg=nx.Graph();Lg.add_nodes_from(v for v in range(N)if v not in H);Lg.add_edges_from(p for p in E if p not in G and not(set(p)&H))
    bad=False
    for B in nx.biconnected_components(Lg):
     J=Lg.subgraph(B);n=len(B)
     if J.number_of_edges()==n*(n-1)//2 or(n%2 and all(d==2 for _,d in J.degree())):continue
     D=tuple(sorted([-low[v]for v in B]+[E[p]if p not in G else -E[p]for p in I.combinations(sorted(B),2)]));gcuts.add(D);log.write(json.dumps({'g':D})+'\n');add(D);bad=True
    if bad:continue
    # F[R] graph, actual seven available-colour sets.
    A=[0]*N
    for u,v in E:
     if (u,v)not in G:A[u]|=1<<v;A[v]|=1<<u
    L=[sum(1<<c for c in range(7)if F[u][c]not in M)for u in range(N)]
    col=[-1]*N;found=set();nodes=[0]
    def dfs(S):
     if len(found)>=40 or(nodes[0]>100000 and found):return
     nodes[0]+=1
     if not S:
      parts=tuple(sorted(tuple(i for i in range(N)if col[i]==c)for c in set(col)))
      found.add(parts);return
     v=-1;k=8;best=0
     for i in range(N):
      if S>>i&1:
       a=L[i]
       for j,c in enumerate(col):
        if c>=0 and A[i]>>j&1:a&=~(1<<c)
       if not a:return
       if a.bit_count()<k:v=i;k=a.bit_count();best=a
     while best and len(found)<40:
      b=best&-best;best^=b;col[v]=b.bit_length()-1;dfs(S^(1<<v))
     col[v]=-1
    dfs((1<<N)-1)
    if not found:
     print(json.dumps(dict(status='BAD_MODEL',E=EE,hC=hC,Q=sorted(G),lists=L,low=sorted(set(range(N))-H),iterations=it,parts=len(seen),seconds=time.monotonic()-start)),flush=True);return
    assert not seen&found
    log.write(json.dumps({'p':sorted(found)})+'\n')
    for p in sorted(found):cut(p)
    seen|=found
    if it%5==0:print('iter',it,'partitions',len(seen),'gcuts',len(gcuts),'seconds',time.monotonic()-start,flush=True)
   print(json.dumps(dict(status='LIMIT',E=EE,hC=hC,iterations=limit,parts=len(seen),gcuts=len(gcuts),seconds=time.monotonic()-start)),flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
