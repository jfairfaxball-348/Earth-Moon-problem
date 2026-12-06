"""Rebuild the type CNF, independently test it, or search from a bank graph."""
import argparse,collections,functools,gzip,itertools as I,json,threading,time
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def edge(a,b):return (min(a,b),max(a,b))
def dump(path,q):Path(path).write_text(json.dumps(q,indent=2)+'\n')
def oracle(s,seconds,assumptions):
 t=threading.Timer(seconds,s.interrupt);t.daemon=True;t.start()
 try:return s.solve_limited(assumptions=assumptions,expect_interrupt=True)
 finally:t.cancel();s.clear_interrupt()
def xor(s,a,b):
    z=s.fresh()
    for c in ((-a,-b,-z),(a,b,-z),(a,-b,z),(-a,b,z)):s.clause(c)
    return z

def majority(s,a,b,c):
    z=s.fresh()
    for l,r in ((a,b),(a,c),(b,c)):
        s.clause([-l,-r,z]);s.clause([l,r,-z])
    return z

def add(s,A,B,f0):
    k=max(len(A),len(B));A=list(A)+[f0]*(k-len(A));B=list(B)+[f0]*(k-len(B))
    out=[];c=f0
    for a,b in zip(A,B):
        out.append(xor(s,xor(s,a,b),c));c=majority(s,a,b,c)
    return out+[c]

class CNF:
 def __init__(self):
  self.K=0;self.C=[];self.f=self.fresh();self.clause([-self.f])
 def fresh(self):self.K+=1;return self.K
 def clause(self,X):self.C.append(list(X))
 def one(self,L):
  self.clause(L)
  for l,r in I.combinations(L,2):self.clause([-l,-r])
 def const_if(self,L,w):
  return [L if w>>i&1 else self.f for i in range(max(1,w.bit_length()))]
 def total(self,A):
  Z=[list(x) for x in A] or [[self.f]]
  while len(Z)>1:
   Z=[add(self,Z[i],Z[i+1],self.f) for i in range(0,len(Z)-1,2)]+(Z[-1:] if len(Z)%2 else [])
  return Z[0]
 def at_least(self,B,n,g=None):
  if n<=0:return
  P=[] if g is None else [-g]
  if n>=1<<len(B):self.clause(P);return
  for i in range(len(B)):
   if n>>i&1:self.clause([*P,B[i],*[-B[j] if n>>j&1 else B[j] for j in range(i+1,len(B))]])

def form(W,Q,*,full=False):
 S=CNF();m=len(W);n=sum(W)
 opts=[];Y=[];orders=[];absent=[]
 for w in W:
  L=[(w,0)]+[(x,w-x) for x in range(1,w//2+1)]
  if not full:L.append((0,0))
  X={p:S.fresh() for p in L};S.one(list(X.values()));opts.append(X)
  A=[S.fresh(),S.fresh()];Y.extend(A)
  for p,v in X.items():
   for t,x in zip(A,p):S.clause([-v,t if x else -t])
  if not full:
   o=X[(0,0)];orders.append(S.const_if(-o,w));absent.append(S.const_if(o,4*w))
 Q={edge(*e) for e in Q};D={};parts=[]
 for i,j in I.combinations(range(2*m),2):
  u,v=i//2,j//2;x,y=i%2,j%2
  if u==v:
   t=Y[j];D[i,j]=t
   R=[S.fresh() for _ in range(max(1,(W[u]**2//4).bit_length()))]
   for p,l in opts[u].items():
    w=p[0]*p[1]
    for h,z in enumerate(R):S.clause([-l,z if w>>h&1 else -z])
   parts.append(R);continue
  if (u,v) not in Q:continue
  t=S.fresh();D[i,j]=t
  S.clause([-t,Y[i]]);S.clause([-t,Y[j]])
  R=[S.fresh() for _ in range((W[u]*W[v]).bit_length())]
  for z in R:S.clause([-z,t])
  for (p,l),(q,r) in I.product(opts[u].items(),opts[v].items()):
   w=p[x]*q[y]
   for h,z in enumerate(R):S.clause([-l,-r,-t,z if w>>h&1 else -z])
  parts.append(R)
 tri=0
 for R in I.combinations(range(2*m),3):
  A=tuple(I.combinations(R,2))
  if all(e in D for e in A):S.clause([-D[e] for e in A]);tri+=1
 U=S.total(parts+absent)
 if not full:S.at_least(S.total(orders),14)
 return S,U,opts,D,tri

def decode(W,Q,M,opts,D):
 E=set();R=[];V=[];X=0
 for w,Q0 in zip(W,opts):
  z=[p for p,t in Q0.items() if t in M];assert len(z)==1
  a,b=z[0];assert a+b in (0,w)
  R.append(z[0]);V.extend((tuple(range(X,X+a)),tuple(range(X+a,X+a+b))));X+=w
 for (i,j),t in D.items():
  if t in M:E.update(edge(x,y) for x,y in I.product(V[i],V[j]))
 U=sorted(v for p in V for v in p);assert len(U)==sum(sum(q) for q in R)
 assert not any(all(e in E for e in I.combinations(z,2)) for z in I.combinations(U,3))
 return U,E,R

def solve(q,T,improve=False):
 W=q['banks'];Q=q['quotient'];S,U,R,D,b=form(W,Q)
 B=4*sum(W)-7;target=B;z0=0;last=None;stats=dict(vars=S.K,clauses=len(S.C),type_triangles=b)
 S.at_least(U,B)
 with Solver(name='g4',bootstrap_with=S.C) as M:
  while time.monotonic()<T-.25:
   z=oracle(M,min(1,max(.06,T-time.monotonic()-.15)),[])
   if z is None:z0+=1;continue
   if z is False:return ('none' if last is None else 'density-max'),last,{**stats,'budget_calls':z0}
   V,E,P=decode(W,Q,set(M.get_model()),R,D)
   assert len(V)>=14
   margin=len(E)-4*len(V)+8;assert margin>0
   assert E<=set(map(tuple,q['edges']))
   last=dict(n=len(V),cap=4*len(V)-8,edges=sorted(E),vertices=V,types=P,margin=margin)
   if not improve:return 'density',last,{**stats,'budget_calls':z0}
   j=len(S.C);S.at_least(U,B+margin)
   for K in S.C[j:]:M.add_clause(K)
 return ('budget' if last is None else 'density'),last,{**stats,'budget_calls':z0}

def controls():
 import random
 r=random.Random(606091413);ncheck=0
 for _ in range(145):
  W=[r.randint(1,3) for _ in range(r.randint(2,5))];Q=[e for e in I.combinations(range(len(W)),2) if r.random()<.57]
  V=[range(t,t+w) for t,w in zip(I.accumulate([0]+W[:-1]),W)]
  E=set().union(*(set(I.combinations(P,2)) for P in V),{edge(x,y) for i,j in Q for x,y in I.product(V[i],V[j])})
  I0={e:i+1 for i,e in enumerate(sorted(E))}
  O=[[-I0[e] for e in I.combinations(tuple(z),2)] for z in I.combinations(range(sum(W)),3) if all(e in E for e in I.combinations(z,2))]
  for k in set([0,len(E),max(0,len(E)-4),r.randrange(len(E)+1)]):
   S,U,A,D,t=form(W,Q,full=True);S.at_least(U,k)
   J=CardEnc.atleast(list(I0.values()),bound=k,top_id=len(E),encoding=EncType.seqcounter)
   with Solver(name='g4',bootstrap_with=O+J.clauses) as a,Solver(name='g4',bootstrap_with=S.C) as b:
    x=a.solve();y=b.solve();assert x==y
    if y:
     L,F,Q0=decode(W,Q,set(b.get_model()),A,D)
     assert len(L)==sum(W) and F<=E and len(F)>=k
   ncheck+=1
 print('all exact fixed-bank triangle controls',ncheck)

def main():
 p=argparse.ArgumentParser();p.add_argument('inputs',type=Path,nargs='*');p.add_argument('--out',type=Path)
 p.add_argument('--seconds',type=float,default=150);p.add_argument('--each',type=float,default=24);p.add_argument('--improve',action='store_true');p.add_argument('--controls',action='store_true');a=p.parse_args()
 if a.controls:controls();return
 a.out.mkdir(exist_ok=True,parents=True);T=time.monotonic()+a.seconds;S=collections.Counter()
 for f in a.inputs:
  if time.monotonic()>T-.6:break
  q=json.loads(f.read_text());z,p,s=solve(q,min(T,time.monotonic()+a.each),a.improve)
  dump(str(a.out/f.name),dict(source=f.name,state=z,obstruction=p,counts=s));S[z]+=1;print(f.name,z,p and p['margin'],s,flush=True)
 dump(str(a.out/'status.json'),dict(counts=dict(S),total=len(a.inputs)))

if __name__=='__main__':main()
