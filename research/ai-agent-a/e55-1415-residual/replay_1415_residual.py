"""Exact remaining H-shape replay for Earth–Moon profile 1415.

The cases are orientations 9 and 13 with remainder 72, and orientation
13 with remainder 7. The pinned 12-vertex body is two K6s with two
cross edges. See the search log for the degree and nonneighbour proof.
The abstract search uses no solver. Its five residual graphs are
verified nonbiplanar by portable reverse-unit-propagation refutations
of independently generated necessary two-triangulation CNFs.
"""
from pathlib import Path
from collections import Counter
from itertools import combinations,product
from concurrent.futures import ProcessPoolExecutor
import argparse,gzip,hashlib,json,sys,zipfile
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))

from replay_saturated_two_gap import canon,linked,verify,bits


C=tuple(range(18));A=tuple(range(6));D=tuple(range(6,12));H=tuple(range(12,18))
R=(18,19);X=tuple(range(20,26))
K=set(product(A,[18]))|set(product(H,[19]))|{(18,20),(19,21),(19,22)}
def ed(u,v):return tuple(sorted((u,v)))
def atlas(slot,shape):
 assert slot in (9,13) and shape in (7,72)
 F=set(combinations(A,2))|set(combinations(D,2))
 F|={(1,11),(3,11)} if slot==9 else {(0,10),(0,11)}
 P=H[1:]
 if shape==7:F|=set(combinations(H[:2],2))|set(combinations(H[2:],2))
 else:F|=set(combinations(P,2))|{(H[0],H[-1])}
 B=set(product((*A,*D),H))
 Z={};N=Counter()
 def add(E,t):
  assert len(E)==55 and all(sum(v in e for e in E)>=5 for v in C)
  p=canon(23,E|K);assert p is not None
  Z.setdefault(p[0],(t,sorted(E)));N[t]+=1
 for U in (A,D):
  for Q in combinations(U,4):
   V=tuple(v for v in U if v not in Q)
   if shape==7:
    add(F|set(product(Q,H[:2]))|set(product(V,H[2:])),0)
   else:
    add(F|set(product(Q,H[:1]))|set(product(V,H[1:-1])),0)
  if shape!=72:continue
  for z in U:
   E0=F|set(product([u for u in U if u!=z],H[:1]))|set(product([z],H[1:-1]))
   assert len(E0)==52
   memo=set()
   def rep(U,E):
    P={}
    for v in U:
     flag=tuple(u for u in C if u not in U and (ed(u,v)in E))
     P.setdefault((flag,v==z),v)
    return list(P.values())
   def extra(Y,left):
    if Y in memo:return
    memo.add(Y)
    E=E0|Y
    if not left:add(E,1);return
    L=rep(A,E)+rep(D,E);R=rep(H[1:-1],E)+[H[0],H[-1]]
    for e in product(L,R):
     if e not in E and e!=(z,H[0]):extra(Y|{e},left-1)
   extra(frozenset(),3)
 print('atlas',slot,shape,len(Z),dict(N),flush=True)
 return list(Z.values())


P=[sum(1<<u for u in U)for U in combinations(C,6)]
P1=[sum(1<<i for i,m in enumerate(P)if m>>u&1)for u in C]
U0=(1<<len(P))-1
F0=set(product(C,R))|{R,(18,20),(19,21)}|(set(combinations(X,2))-{(20,21)})|set(product(H,[20]))|set(product(A,[21]))
miA=sum(1<<u for u in A);miH=sum(1<<u for u in H)

def work(arg):
 i,(t,E0)=arg;E=set(map(tuple,E0));N=Counter();out=[]
 def ms(W):return sum(1<<u for u in W)
 adj=[sum(1<<v for v in C if v!=u and ed(u,v)in E)for u in C]
 def clq(s,W):
  if not s:yield 0;return
  while W.bit_count()>=s:
   b=W&-W;W^=b;k=b.bit_length()-1
   for z in clq(s-1,W&adj[k]):yield b|z
 Z0=(1<<18)-1
 if next(clq(7,Z0),None)is not None:return i,t,{'CORE_K7':1},[]
 T=U0
 for a,b,c in combinations(C,3):
  if adj[a]&((1<<b)|(1<<c))or adj[b]>>c&1:continue
  M=(1<<a)|(1<<b)|(1<<c)
  if not (M&miA and M&miH):return i,t,{'PIN_ALPHA4':1},[]
  W=Z0&~(M|adj[a]|adj[b]|adj[c])
  if W:return i,t,{'CORE_ALPHA4':1},[]
  T&=P1[a]|P1[b]|P1[c]
 L=E|F0
 J,w=linked(26,L)
 if J:
  assert verify(J,w[0]);return i,t,{'BASE_LINK':1},[]
 K=[];D0=[]
 for k in (4,5,6):
  for s in clq(k,Z0):
   v=int(s&miA==s)+int(s&miH==s)
   t0=9-k-v
   if t0<=4:K.append((s,t0))
   if k<5:continue
   e=sum(((s>>u)^(s>>v))&1 for u,v in E)
   need=4*k-(k*(k-1)//2)-e-(s&miA).bit_count()-(s&miH).bit_count()
   if need>0:D0.append((s,need))
 M=[P[v]for v in bits(T)]
 if not M:return i,t,{'NO_MASK':1},[]
 Z=[(m,tuple((m&s).bit_count()for s,_ in D0),tuple(j for j,(s,_)in enumerate(K)if m&s==s))for m in M]
 top=[None]*len(Z);v=[0]*len(D0)
 for l in range(len(Z)-1,-1,-1):
  v=[max(a,b)for a,b in zip(v,Z[l][1])];top[l]=tuple(v)
 def rec(n,k,need,counts,Q):
  if any(d>0 and (not n or n*top[k][i]<d)for i,d in enumerate(need)):
   N['PREFIX_EULER']+=1;return
  if n==0:
   H0=L|{(u,x)for x,s in zip(X[2:],Q)for u in bits(s)}
   assert len(H0)==144
   J,w=linked(26,H0)
   if J:
    assert verify(J,w[0]);N['LINK']+=1;return
   N['OPEN']+=1
   out.append(dict(n=26,edges=sorted(H0),scope=i))
   return
  for l in range(k,len(Z)):
   m,p,ix=Z[l]
   if any(counts[j]==1 for j in ix):
    N['PREFIX_K9']+=1;continue
   cc=list(counts)
   for j in ix:cc[j]-=1
   rec(n-1,l,tuple(x-y for x,y in zip(need,p)),cc,(*Q,m))
 rec(4,0,tuple(n for _,n in D0),tuple(n for _,n in K),())
 return i,t,dict(N),out



def model(E,n=26,full=False):
 E=tuple(sorted(set(map(tuple,E))))
 assert len(E)==144
 I={e:i+1 for i,e in enumerate(E)};clauses=[];N=len(I)
 def fresh():
  nonlocal N
  N+=1;return N
 def add(*s):
  Q=tuple(dict.fromkeys(s))
  assert all(Q) and not set(Q)&{-s for s in Q}
  clauses.append(Q)
 def most(L,k):
  if k>=len(L):return
  if not k:
   for x in L:add(-x)
   return
  P=[]
  for i,x in enumerate(L):
   Q=[fresh()for _ in range(min(i+1,k))]
   add(-x,Q[0])
   for j,v in enumerate(P):
    add(-v,Q[j])
    if j+1<len(Q):add(-v,-x,Q[j+1])
    else:add(-v,-x)
   P=Q
 def least(L,k):
  if len(L)<k:add();return
  for Y in combinations(range(len(L)),k-1):
   S=set(Y)
   add(*(v for i,v in enumerate(L)if i not in S))
 add(I[18,19])
 Nbr=[set()for _ in range(n)];E0=set(E)
 for u,v in E:Nbr[u].add(v);Nbr[v].add(u)
 d={}
 for t in combinations(range(n),3):
  G=tuple(combinations(t,2))
  if not set(G)<=E0:continue
  for c in (1,-1):
   x=fresh()
   for e in G:add(-x,c*I[e]);d.setdefault((e,c),[]).append(x)
 for e,o in I.items():
  for c in (1,-1):
   F=d.get((e,c),[])
   if len(F)<=1:add(-c*o)
   else:
    for i,x in enumerate(F):add(-c*o,*(y for j,y in enumerate(F)if j!=i))
    most(F,2)
 for u in range(n):
  be=[I[tuple(sorted((x,u)))]for x in sorted(Nbr[u])]
  for c in (1,-1):least([c*x for x in be],3)
 for K in combinations(range(n),5):
  Q=tuple(combinations(K,2))
  if set(Q)<=E0:
   for c in (1,-1):add(*(c*I[e]for e in Q))
 for U in combinations(range(n),3):
  Q=set.intersection(*(Nbr[v]for v in U))
  for V in combinations(sorted(Q),3):
   if U<V:
    T=[I[tuple(sorted((u,v)))]for u in U for v in V]
    for c in (1,-1):add(*(c*x for x in T))
 if full:
  for c in (1,-1):most([c*x for x in I.values()],72)
 # This pinned false variable makes the first n clauses harmless
 # markers for mapping internal SAT literal IDs to this encoder.
 z=fresh()
 return N,[(-z,x)for x in range(1,z)]+[(-z,)]+clauses


class Checker:
 def __init__(self,n):
  self.n=n;self.C=[];self.groups=[[]for _ in range(2*n+1)];self.units=[];self.empty=False
 def add(self,Q):
  R=list(dict.fromkeys(Q))
  if any(-x in R for x in R):return
  if not R:self.empty=True;return
  if len(R)==1:self.units.append(R[0]);return
  i=len(self.C);self.C.append(R);self.groups[R[0]].append(i);self.groups[R[1]].append(i)
 def rup(self,Q):
  if self.empty:return True
  val=[0]*(self.n+1);queue=[]
  def put(v):
   x=abs(v);k=1 if v>0 else -1
   w=val[x]
   if w==-k:return False
   if w==0:val[x]=k;queue.append(v)
   return True
  for v in self.units:
   if not put(v):return True
  for v in Q:
   if not put(-v):return True
  p=0
  while p<len(queue):
   a=queue[p];p+=1;c=-a;J=self.groups[c];i=0
   while i<len(J):
    nr=J[i];K=self.C[nr]
    if K[1]!=c:
     assert K[0]==c
     K[0],K[1]=K[1],K[0]
    b=K[0];f=val[abs(b)]
    if f and (f>0)==(b>0):i+=1;continue
    for j in range(2,len(K)):
     z=K[j];r=val[abs(z)]
     if not r or (r>0)==(z>0):
      K[1],K[j]=z,c;J[i]=J[-1];J.pop();self.groups[z].append(nr);break
    else:
     if f:return True
     assert put(b);i+=1
  return False




def confirm(q,s):
 n,F=model(q["edges"],q["n"])
 fixed=set();old=F[:]
 while True:
  u={L[0]for L in old if len(L)==1}-fixed
  if not u:break
  assert not any(-x in (u|fixed) for x in u)
  fixed.update(u)
  old=[tuple(x for x in L if -x not in u)for L in old if not any(x in u for x in L)]
 check=Checker(n)
 for C0 in old:check.add(C0)
 seen_end=False;additions=0
 for w in s.splitlines():
  z=tuple(map(int,w.split()));assert z[-1]==0 and all(0<abs(x)<=n for x in z[:-1])
  L=z[:-1];additions+=1
  assert not seen_end
  if any(x in fixed for x in L):continue
  T=tuple(x for x in L if -x not in fixed)
  assert check.rup(T),(q['hash'],additions)
  check.add(T)
  if not L:seen_end=True
 assert seen_end
 return additions

def run():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--jobs",type=int,default=2)
 a=p.parse_args();root=Path(__file__).resolve().parent
 D=json.loads((root/"residual_graphs.json").read_text())
 expected={(9,72):(1771,947,2),(13,72):(1771,1004,3),(13,7):(5,24,0)}
 found=[]
 with ProcessPoolExecutor(a.jobs)as ex:
  for i,k in ((9,72),(13,72),(13,7)):
   Z=atlas(i,k);S=[];N=Counter()
   for _,_,t,H0 in ex.map(work,enumerate(Z),chunksize=3):
    N.update(t);S.extend(tuple(map(tuple,q["edges"]))for q in H0)
   assert (len(Z),N["LINK"],len(S))==expected[i,k]
   H1=[tuple(map(tuple,q["edges"]))for q in D if q["orientation"]==i and q["shape"]==k]
   assert sorted(S)==sorted(H1)
   found.extend((i,k,E)for E in S)
   print("abstract",i,k,len(Z),N["LINK"],len(S),flush=True)
 assert len(found)==len(D)==5
 with zipfile.ZipFile(root/"geometry_rup.zip")as z,ProcessPoolExecutor(a.jobs)as ex:
  assert set(z.namelist())=={q["hash"]+".rup.gz"for q in D}
  futures=[]
  for q in D:
   s=gzip.decompress(z.read(q["hash"]+".rup.gz"))
   assert hashlib.sha256(s).hexdigest()==q["proof_sha256"]
   futures.append((q["hash"],ex.submit(confirm,q,s)))
  for h,fu in futures:print("geometry",h,fu.result(),"checked RUP steps",flush=True)
 print("all three residual shapes excluded")
if __name__=="__main__":
 run()
