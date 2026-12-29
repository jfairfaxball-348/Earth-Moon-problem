#!/usr/bin/env python3
# Order23 J13 arbitrary exterior list obstruction, E87/88, fixed g and hU.
import itertools as I,json,sys,time
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import CNF,IDPool
import networkx as nx
N=10;U=range(6);T=range(6,10);E=[p for p in I.combinations(range(N),2) if p[0]<6]
def build(EE,g,hu,jmin=43,nonempty=True):
 H=set(range(hu))|set(range(6,6+g));h=len(H);HJ=2*EE-161-h;rb=EE-jmin-31-h
 if rb<0 or HJ<0 or HJ>13:return None
 V=IDPool();m={p:V.id(('m',p)) for p in E};b=[[V.id(('b',i,c)) for c in range(7)] for i in range(N)];cnf=CNF()
 def atmost(L,k):
  if k<0:cnf.append([])
  elif k<len(L):cnf.extend(CardEnc.atmost(L,bound=k,vpool=V,encoding=EncType.seqcounter).clauses)
 def atleast(L,k):
  if k>len(L):cnf.append([])
  elif k>0:cnf.extend(CardEnc.atleast(L,bound=k,vpool=V,encoding=EncType.seqcounter).clauses)
 atmost(list(m.values()),rb)
 # Within an interchangeable high/low U/T class order total missing degrees.
 for group in [list(range(hu)),list(range(hu,6)),list(range(6,6+g)),list(range(6+g,10))]:
  for u,v in zip(group,group[1:]):
   Lu=[x for p,x in m.items()if u in p];Lv=[x for p,x in m.items()if v in p]
   # sum(Lu) >= sum(Lv) iff for each threshold k not(sum(Lu)<k and sum(Lv)>=k).
   # Direct common totalizer using shared unary DP literals; <=9 entries.
   def thresh(L):
    prev=[V.id()];cnf.append([prev[0]])
    for x in L:
     nxt=[prev[0]]
     for k in range(1,len(prev)+1):
      a=prev[k]if k<len(prev)else -prev[0];b=prev[k-1];z=V.id()
      cnf.extend([[-a,z],[-b,-x,z],[-z,a,b],[-z,a,x]]);nxt.append(z)
     prev=nxt
    return prev
   Uth=thresh(Lu);Vth=thresh(Lv)
   for x,y in zip(Uth[1:],Vth[1:]):cnf.append([x,-y])

 # Lex-sort the forbidden-colour columns, valid global colour relabeling.
 for c in range(6):
  # prefix equality means no 0,1 pair at next row, i.e. column c >= c+1.
  eq=V.id();cnf.append([eq])
  for i in range(N):
   x,y=b[i][c],b[i][c+1]
   cnf.append([-eq,x,-y]);z=V.id()
   cnf.extend([[-z,eq],[-z,-x,y],[-z,x,-y],[-eq,-x,-y,z],[-eq,x,y,z]])
   eq=z

 for i in range(N):
  # forbidden count + present ext degree <= actual total degree
  atmost(b[i]+[-v for p,v in m.items() if i in p],7+int(i in H))
  if nonempty:atmost(b[i],6)
 # maximal-high independent T4 constraint
 if g<=2:
  L=[]
  for p,v in m.items():
   if p[1]>=6:
    L.append(v)
    if p[1] in H:
     z=V.id();cnf.append([-z,v]);cnf.append([-v,z]);L.append(z)
  atleast(L,2*HJ-3*g-4)
 elif g==3:atleast([v for p,v in m.items() if p[1]>=6 and p[1] in H],HJ-6)
 for S in I.combinations(range(N),4):
  if len(set(S)&H)>g:cnf.append([-m[p] for p in I.combinations(S,2) if p in m])
 # no K7 in exterior
 for t in T:cnf.append([m[p] for p in I.combinations(tuple(U)+(t,),2)])
 # low subgraph Gallai necessary diamond/C4 exclusions (and dynamic exact blocks)
 for S in I.combinations([v for v in range(N) if v not in H],4):
  P=list(I.combinations(S,2))
  # Missing ext T-T permanently. For diamond missing exactly one, C4 two disjoint.
  for R in [(p,) for p in P]+[(a,c)for a,c in I.combinations(P,2)if not(set(a)&set(c))]:
   if any(p not in m and p not in R for p in P):continue
   cnf.append([-m[p] if p in R else m[p] for p in P if p in m])
 return cnf,V,m,b,H
def findcolor(A,L):
 C=[-1]*N
 def rec(S):
  if not S:return C[:]
  v=-1;best=0;k=8
  for i in range(N):
   if S>>i&1:
    a=L[i]
    for j,x in enumerate(C):
     if x>=0 and A[i]>>j&1:a&=~(1<<x)
    if not a:return None
    if a.bit_count()<k:v=i;best=a;k=a.bit_count()
  while best:
   z=best&-best;best-=z;C[v]=z.bit_length()-1
   r=rec(S^(1<<v))
   if r is not None:return r
  C[v]=-1;return None
 return rec((1<<N)-1)
def solve(EE,g,hu,jmin=43,limit=10000):
 t=time.monotonic();B=build(EE,g,hu,jmin)
 if B is None:return dict(status='DIRECT')
 cnf,V,m,b,H=B;parts=set();cuts=[];gcuts=set()
 with Solver(name='cadical195',bootstrap_with=cnf.clauses) as s:
  for it in range(limit):
   if not s.solve():return dict(status='UNSAT',parts=[list(p) for p in sorted(parts)],gcuts=[list(z) for z in sorted(gcuts)],seconds=time.monotonic()-t)
   M=set(s.get_model());missing={p for p,v in m.items() if v in M};G=set(E)-missing
   # exact Gallai low subgraph: each bad block yields an induced pattern forbidden.
   Lg=nx.Graph();Lg.add_nodes_from(v for v in range(N) if v not in H);Lg.add_edges_from(p for p in G if not(set(p)&H))
   bad=False
   for B0 in nx.biconnected_components(Lg):
    L0=Lg.subgraph(B0);n=len(B0)
    if L0.number_of_edges()==n*(n-1)//2 or (n%2 and all(d==2 for v,d in L0.degree())):continue
    c=tuple(sorted(m[p] if p in G else -m[p] for p in I.combinations(sorted(B0),2) if p in m))
    # If edge currently present, to change pattern it must become missing; vice versa.
    assert c not in gcuts;gcuts.add(c);s.add_clause(list(c));bad=True
   if bad:continue
   A=[0]*N
   for u,v in G:A[u]|=1<<v;A[v]|=1<<u
   L=[sum(1<<c for c in range(7)if b[i][c]not in M)for i in range(N)]
   col=findcolor(A,L)
   if col is None:return dict(status='BAD',missing=sorted(missing),L=L,parts=len(parts),gcuts=len(gcuts),seconds=time.monotonic()-t)
   d={};p=tuple(d.setdefault(c,len(d)) for c in col)
   assert p not in parts;parts.add(p)
   graph=[-m[q] for q in E if p[q[0]]==p[q[1]]]
   # A Hall witness certifies no injective assignment of colours to these
   # independent classes: X selected classes, Y commonly blocked colours,
   # |X|+|Y|>=8. If a class has an internal edge, graph guard bypasses.
   xs=[V.id()for k in range(len(d))];ys=[V.id()for c in range(7)]
   for C in CardEnc.atleast(xs+ys,bound=8,vpool=V,encoding=EncType.seqcounter).clauses:s.add_clause(graph+C)
   for k,x in enumerate(xs):
    for c,y in enumerate(ys):
     s.add_clause(graph+[-x,-y]+[b[u][c]for u in range(N)if p[u]==k])
 return dict(status='LIMIT',parts=len(parts),gcuts=len(gcuts),seconds=time.monotonic()-t)
if __name__=='__main__':
 e,g,hu=map(int,sys.argv[1:4]);r=solve(e,g,hu)
 print(json.dumps(dict(E=e,g=g,hu=hu,**r)),flush=True)

