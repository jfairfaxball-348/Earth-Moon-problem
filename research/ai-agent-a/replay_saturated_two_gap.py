"""AI Agent A: portable replay for the saturated two-gap clique-mask slice.

Scope: two adjacent roots see exactly the 16 common core vertices; each
of eight outsiders sees five core vertices and the outsider graph is
K8 minus two edges. The core has exactly 45 edges, minimum core degree
at least five, independence number of the full graph at most three,
and no K9. Both masks on each missing outsider edge are cliques.
See the accompanying search-log proof for the finite core atlas.

Run with Python 3.10+; no solver, network, or input files are needed.
Each linking obstruction is checked by a separate set-based traversal.
The K8 link uses selene_opus, "A linking lemma for biplanarity", v2,
Lemma 1 (https://rstation.ai/problems/earth_moon/papers/13/v2).
Biplanar graphs containing K9 are impossible (thickness of K9 is 3).
In any link, the union of the disjoint second-side K8s is the Z of the
lemma, and contracting the relevant identified pair creates one K9.
"""

from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
import argparse
import hashlib
import json

def bits(S):
 while S:
  x=S&-S
  S^=x
  yield x.bit_length()-1


def canon(n,E,cap=12000):
 A=[0]*n
 for u,v in E:A[u]|=1<<v;A[v]|=1<<u
 B=defaultdict(list)
 for u in range(n):B[A[u].bit_count()].append(u)
 C=tuple(tuple(B[d])for d in sorted(B));nodes=0
 def refine(C):
  while True:
   U=[sum(1<<u for u in c)for c in C];L=[]
   for R in C:
    K=defaultdict(list)
    for u in R:K[tuple((A[u]&s).bit_count()for s in U)].append(u)
    L.extend(tuple(K[q])for q in sorted(K))
   if len(L)==len(C):return C
   C=tuple(L)
 def visit(C):
  nonlocal nodes
  nodes+=1
  if nodes>cap:raise TimeoutError
  C=refine(C)
  if len(C)==n:
   P=tuple(x[0]for x in C);code=tuple((i,j)for i,j in combinations(range(n),2)if A[P[i]]>>P[j]&1)
   return code,P
  k=min((i for i,c in enumerate(C)if len(c)>1),key=lambda i:(len(C[i]),i));R=C[k];S=[];Z=None
  for v in R:
   if any(not((A[v]^A[u])&~((1<<u)|(1<<v)))for u in S):continue
   S.append(v);ret=visit(C[:k]+((v,),tuple(u for u in R if u!=v))+C[k+1:])
   if Z is None or ret<Z:Z=ret
  return Z
 try:return visit(C)
 except TimeoutError:return None
def hash0(E):return hashlib.sha256(str(E).encode()).hexdigest()[:20]


def isets(C,k):
 def go(S,P,k):
  if k==0:yield P;return
  while S.bit_count()>=k:
   v=S&-S;S^=v;i=v.bit_length()-1
   yield from go(S&C[i],P+(i,),k-1)
 yield from go((1<<len(C))-1,(),k)


def cliques(n,G,k):
 H=[0]*n
 for u,v in G:H[u]|=1<<v;H[v]|=1<<u
 return tuple(isets(H,k)),H

def linked(n,G):
 Q,H=cliques(n,G,8);W0=[(t,sum(1<<u for u in t),frozenset(combinations(t,2))) for t in Q]
 U=(1<<n)-1
 for S,B,Es in W0:
  for a in bits(U&~B):
   C=B&~H[a]
   if not C:return Es|{tuple(sorted((a,b)))for b in S},('K9',S,a)
   if C.bit_count()>4:continue # time-saving scope only; never assume no certificate
   T=set(Es)|{tuple(sorted((a,b)))for b in S if H[a]>>b&1}
   for c in bits(C):
    avail=(H[a]|H[c])&~(B|1<<a)
    hit=next(((Z,Ez)for Z,M,Ez in W0 if M&avail==M),None)
    if hit is None:break
    Z,Ez=hit;T|=Ez;T|={tuple(sorted((a if H[a]>>u&1 else c,u)))for u in Z}
   else:
    assert T<=G
    return T,('link',S,a,tuple(bits(C)))
 return None,None



def verify(E,reason):
 A=[set()for _ in range(26)]
 for u,v in E:A[u].add(v);A[v].add(u)
 def cliques(k,vs,L=()):
  if not k:yield set(L);return
  while len(vs)>=k:
   v=min(vs);vs.remove(v);yield from cliques(k-1,vs&A[v],L+(v,))
 if reason=='K9':return next(cliques(9,set(range(26))),None) is not None
 assert reason=='link',reason
 cs=list(cliques(8,set(range(26))))
 return any(all(any(T.isdisjoint(Q|{a}) and T<=A[a]|A[b] for T in cs)for b in Q-A[a])for Q in cs for a in set(range(26))-Q)


C=tuple(range(16));D=tuple(range(6));A=tuple(range(6,11));B=tuple(range(11,16));X=tuple(range(18,26));R=(16,17)
F=set(combinations(D,2))|set(combinations(A,2))|set(combinations(B,2))
P=(set(combinations(X,2))-{X[:2]})|set(product(C,R))|{R}|set(product(A,X[:1]))|set(product(B,X[1:2]))
K=set(product(A,[16]))|set(product(B,[17]))|{(16,18),(17,19),(17,20)}
def ed(u,v):return tuple(sorted((u,v)))
@lru_cache(None)
def folds(a,b,k,lo):
 if not k:return ((),)if a==b==0 else ()
 Z=[]
 for h,w in product(range(a+1),range(b+1)):
  if (h,w)<lo:continue
  for K0 in folds(a-h,b-w,k-1,(h,w)):Z.append(((h,w),*K0))
 return tuple(Z)


def atlas_low():
 M={}; raw=Counter()
 def add(E,j):
  assert len(E)==45 and all(sum(u in r for r in E)>=5 for u in C)
  raw[j]+=1
  z,p=canon(21,E|K);assert z is not None
  M.setdefault(z,(j,sorted(E)))
 for Z in folds(5,5,6,(0,0)):
  a=b=0;E=F.copy()
  for d,(u,v) in zip(D,Z):
   E.update((d,x)for x in (*A[a:a+u],*B[b:b+v]));a+=u;b+=v
  assert a==b==5;add(E,0)
 for Z in folds(4,4,6,(0,0)):
  a=b=1;E=F|{(A[0],B[0])}
  for d,(u,v) in zip(D,Z):
   E.update((d,x)for x in (*A[a:a+u],*B[b:b+v]));a+=u;b+=v
  assert a==b==5
  for e in product(D,A+B):
   if e not in E:add(E|{e},1)
 print('raw',dict(raw),flush=True)
 return list(M.values())

def run(arg):
 i,(j,E0)=arg; E=set(map(tuple,E0));T=Counter(); O=[]
 def mask(U):return sum(1<<u for u in U)
 clique={k:[mask(Q)for Q in combinations(C,k)if set(combinations(Q,2))<=E]for k in range(1,8)}
 if clique[7]:return i,j,{'CORE_K7':1},[]
 ta=[mask(Q)for Q in product(D,A,B) if E.isdisjoint(ed(*r)for r in combinations(Q,2))]
 Z=[(s,Q)for Q in combinations(C,5)for s in [mask(Q)]if all(s&t for t in ta)]
 masks={s:Q for s,Q in Z}; S=set(masks);a,b=mask(A),mask(B)
 assert a in S and b in S
 opp=set()
 for s in clique[6]:
  R0=tuple(u for u in C if not s>>u&1)
  for Q in combinations(R0[1:],4):
   p=mask((R0[0],*Q));q=65535^s^p
   if p in S and q in S:opp.add((min(p,q),max(p,q)))
 CL=[]
 for k in (5,6):
  for s in clique[k]:
   c=sum(((s>>u)^(s>>v))&1 for u,v in E)
   lim=4*k-k*(k-1)//2-c-(s&a).bit_count()-(s&b).bit_count()
   if lim>0:CL.append((s,lim))
 # Any clique using roots has no outsiders. Such a K9 is handled by CORE_K7.
 # No nonempty core clique can be supported by both endpoints of either gap.
 QF=[(k,s,9-k-int(s&a==s)-int(s&b==s))for k in range(1,7)for s in clique[k]]
 QF=[(k,s,d)for k,s,d in QF if d<=6]
 
 def go(kind,head):
  h=[tuple((s&u).bit_count()for s,_ in CL)for u in head]
  need=tuple(d-sum(x[t]for x in h)for t,(_,d) in enumerate(CL))
  qneed=tuple(d-sum(s&u==s for u in head)for _,s,d in QF)
  if min(qneed,default=1)<=0:T[str(kind)+'EARLY_K9']+=1;return
  hlen=6-len(head)
  # Future vertices are mutually adjacent, and see all the existing outsiders.
  ZD=[]
  for u in sorted(S):
   cx=tuple((s&u).bit_count()for s,_ in CL)
   qx=tuple(t for t,(_,s,d) in enumerate(QF)if s&u==s)
   ZD.append((u,cx,qx))
  CLM=[tuple(max(p[t]for _,p,_ in ZD[k:])for t in range(len(CL)))for k in range(len(ZD))]
  def rec(m,k,cl,counts,J):
   if any(d>0 and (not m or m*CLM[k][t]<d)for t,d in enumerate(cl)):
    T[str(kind)+'DENSITY_PREFIX']+=1;return
   if not m:
    missing=(18,20) if kind==0 else (20,21)
    H=(E|P|{(u,x)for x,s in zip(X[2:],(*head,*J))for u in masks[s]})-{missing}
    assert len(H)==144
    L,w=linked(26,H)
    if L:
     assert verify(L,w[0])
     T[str(kind)+'LINK']+=1
     return
    T[str(kind)+'ABSTRACT']+=1;O.append(dict(n=26,edges=sorted(H),roots=R,scope=[i,kind]));return
   for l in range(k,len(ZD)):
    u,x,Q=ZD[l]
    if any(counts[t]==1 for t in Q):T[str(kind)+'K9_PREFIX']+=1;continue
    cc=list(counts)
    for t in Q:cc[t]-=1
    rec(m-1,l,tuple(y-v for y,v in zip(cl,x)),cc,(*J,u))
  rec(hlen,0,need,qneed,())
 for p,q in sorted(opp):
  if p==a:go(0,(q,))
  if q==a:go(0,(p,))
  go(1,(p,q))
 return i,j,dict(T),O



def parts(U):
 if not U:yield ();return
 a,*W=U
 for M in parts(W):
  yield ((a,),*M)
  for j in range(len(M)):yield (*M[:j],(a,*M[j]),*M[j+1:])

def atlas234(j):
 Z={};T=Counter(); Cross=tuple(product(A,B))
 def add(E,t):
  assert len(E)==45 and all(sum(u in e for e in E)>=5 for u in C)
  T[t]+=1;c=canon(21,E|K);assert c is not None;Z.setdefault(c[0],(t,sorted(E)))
 if j==4:
  # One-D contact: retained a meets the other five in D, and degree
  # equality leaves one D edge to the only B uncovered by the matching.
  for P,Q in ((A,B),(B,A)):
   for d in D[:2]:
    add(F|{ed(P[0],u)for u in D[1:]}|{ed(a,b)for a,b in zip(P[1:],Q[1:])}|{ed(d,Q[0])},0)
 # Five-D contact: d0 is the sole D not in that mask.
 for p,q in product(range(6),repeat=2):
  h=p+q;I=10-j
  if not 5<=h<=I:continue
  U=(*A[:p],*B[:q]);Y=set(product(A[p:],B[q:]))
  if len(Y)>j:continue
  E0=F|{(D[0],u)for u in U}|Y
  for X0 in combinations([e for e in Cross if e not in Y],j-len(Y)):
   V=tuple(u for u in A+B if u not in U and all(u not in e for e in (*Y,*X0)))
   if len(V)>I-h:continue
   for M in parts(V):
    W={(d,u)for d,L in zip(D[1:],M)for u in L}
    for L in combinations([(d,u)for d,u in product(D[1:],A+B)if (d,u)not in W],I-h-len(V)):
     add(E0|set(X0)|W|set(L),1)
 print('raw',j,dict(T),'atlas',len(Z),flush=True)
 return list(Z.values())



def atlas5():
 Z={}
 def add(E,j):
  assert len(E)==45
  if not all(sum(u in xy for xy in E)>=5 for u in C):return
  p=canon(21,E|K)
  assert p is not None
  Z.setdefault(p[0],(j,sorted(E)))
 for P0,Q in ((A,B),(B,A)):
  # Four concentrated D bridges and the forced complete cross row.
  E=F|{ed(D[0],u)for u in P0[1:]}|{ed(P0[0],u)for u in Q}
  for u,v in product(D,A+B):
   if (u,v) not in E:add(E|{(u,v)},0)
  # Five D bridges to one side entirely, or split four and one.
  F0=F|{ed(D[0],u)for u in P0}
  for p in combinations_with_replacement(P0,5):add(F0|{ed(u,v)for u,v in zip(p,Q)},1)
  F0=F|{ed(D[0],u)for u in (*P0[1:],Q[0])}|{ed(P0[0],u)for u in Q[1:]}
  for a,b in product(A,B):
   if (a,b)not in F0:add(F0|{(a,b)},2)
 return list(Z.values())


def atlas6():
 Z=[]
 # At J=6 there must be a five-D contact mask. Its sole noncontact d
 # has four bridges to a single side; the remaining side-vertex sees
 # the whole opposite K5. One additional A-B edge is free.
 for P0,Q in ((A,B),(B,A)):
  E=F|{ed(D[0],u)for u in P0[1:]}|{ed(P0[0],u)for u in Q}|{ed(P0[1],Q[0])}
  assert len(E)==45
  Z.append((6,sorted(E)))
 return Z


def try9(E):
 N=26;V=range(N);pairs=[[]for u in V];trips=[[]for u in V]
 for r,M in [(2,pairs),(3,trips)]:
  for Q in combinations(V,r):
   if not E.isdisjoint(combinations(Q,2)):continue
   S=sum(1<<u for u in Q)
   for u in Q:M[u].append((S,Q))
 @lru_cache(None)
 def rec(S,b):
  if S==0:return () if not b else None
  if S.bit_count()%3!=(2*b)%3:return None
  x0=None
  for v in V:
   if not S>>v&1:continue
   Z=[(m,K,0)for m,K in trips[v]if m&S==m]
   if b:Z.extend((m,K,1)for m,K in pairs[v]if m&S==m)
   if not Z:return None
   if x0 is None or len(x0)>len(Z):x0=Z
  for m,K,k in x0:
   Q=rec(S^m,b-k)
   if Q is not None:return (K,*Q)
  return None
 P=rec((1<<26)-1,1)
 if P is not None:
  assert len(P)==9 and sorted(v for K in P for v in K)==list(V) and all(E.isdisjoint(combinations(K,2))for K in P)
 return P,rec.cache_info().currsize


def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--jobs",type=int,default=3)
 args=p.parse_args()
 assert args.jobs>=1
 # The counts in the first tuple are labelled survivors, in the second
 # separately rechecked links. In lowJ there are also length-prefix cuts.
 expected={0:1832,2:39,3:38,4:39,5:26,6:2}
 atlas={0:atlas_low(),**{j:atlas234(j) for j in (2,3,4)},5:atlas5(),6:atlas6()}
 assert {j:len(Z) for j,Z in atlas.items()}==expected
 representatives={}
 total=Counter()
 observed={}
 with ProcessPoolExecutor(args.jobs)as pool:
  for j,Z in atlas.items():
   cnt=Counter()
   for i,t,k,out in pool.map(run,enumerate(Z),chunksize=3):
    cnt.update(k)
    for q in out:
     E=set(map(tuple,q["edges"]))
     ca=canon(26,E)
     assert ca is not None
     key,perm=ca
     if key not in representatives:
      assert all(not E.isdisjoint(combinations(U,2)) for U in combinations(range(26),4))
      P,_=try9(E)
      assert P is not None
      representatives[key]=(E,perm,P)
     E0,Q,P=representatives[key]
     m=dict(zip(Q,perm))
     assert {ed(m[u],m[v])for u,v in E0}==E
     assert len(P)==9 and sorted(m[u]for U in P for u in U)==list(range(26))
     assert all(ed(m[u],m[v])not in E for U in P for u,v in combinations(U,2))
   total.update(cnt)
   observed[j]=(cnt["0ABSTRACT"]+cnt["1ABSTRACT"],cnt["0LINK"]+cnt["1LINK"])
   print(j, len(Z), observed[j], len(representatives),flush=True)
 assert observed=={0:(1409,8261),2:(22,338),3:(28,308),4:(102,487),5:(1417,12037),6:(272,1754)}
 print("verified",sum(expected.values()),"pinned core classes",sum(a for a,b in observed.values()),"labelled nine-colourings")
 print("distinct coloured graphs",len(representatives))
 print("terminal counts",dict(sorted(total.items())))

if __name__=="__main__":
 main()
