"""Constructive search beyond series-parallel quotients: six weighted K4 threads."""
import argparse,collections,functools,itertools as I,json,random,time
from pathlib import Path
K=list(I.combinations(range(4),2))
CYCLES=[tuple(K.index(tuple(sorted((u,v)))) for u,v in zip(J,J[1:]+J[:1]))
 for J in [*I.combinations(range(4),3),(0,1,2,3),(0,1,3,2),(0,2,1,3)]]
@functools.lru_cache(maxsize=8192)
def path_int(W,k):
 b=W[-1];lo=hi=b
 if max(W)>k:return ()
 for a,c in reversed(tuple(zip(W,W[1:]))):
   if a+c>k:return ()
   lo,hi=max(0,a+b-k,a+c+b-k-hi),min(a,b,b-lo)
   if lo>hi:return ()
 return lo,hi
@functools.lru_cache(maxsize=64)
def masks(k,n):
 return tuple(sum(x) for x in I.combinations((1<<v for v in range(k)),n))
@functools.lru_cache(maxsize=75000)
def master(k,W,V):
  if any(not x for x in V):return False
  a,b,c,d=W
  A=(1<<a)-1
  A0,B0,C0,D0,E0,F0=V
  def fits(H,V0):return V0[0]<=H.bit_count()<=V0[1]
  L=[z for z in masks(k,c) if fits(A&z,B0)]
  R=[z for z in masks(k,d) if fits(A&z,C0)]
  for j in range(A0[0],A0[1]+1):
    B=((1<<j)-1)|(((1<<(b-j))-1)<<a)
    LL=[z for z in L if fits(B&z,D0)]
    RR=[z for z in R if fits(B&z,E0)]
    if not LL or not RR:continue
    X=A&B;Y=(A|B)^X;seen=set()
    for c0 in LL:
      key=((c0&X).bit_count(),(c0&A&~B).bit_count(),(c0&Y&~A).bit_count())
      if key in seen:continue
      seen.add(key)
      for d0 in RR:
         if fits(c0&d0,F0):return True
  return False

def literal(W,H,edges,mask=None):
    sizes=list(W);Q=[]
    for (a,b),H0 in zip(K,H):
       Z=[a]
       for x in H0:Z.append(len(sizes));sizes.append(x)
       Z.append(b);Q.extend(zip(Z,Z[1:]))
    B=[list(range(i,i+v)) for i,v in zip(I.accumulate([0]+sizes[:-1]),sizes)]
    E={tuple(sorted(x)) for j,l in Q for x in I.product(B[j],B[l])}
    if not edges:return E,sizes,Q
    E.update(e for x in B for e in I.combinations(x,2))
    return sum(sizes),E,sizes,Q

def data(W,H):
 return tuple((W[a],*X,W[b]) for (a,b),X in zip(K,H))
def controls(T):
 V=[len(x)-1 for x in T]
 bags=[sum(x[1:-1]) for x in T]
 CE=[sum(a*b for a,b in zip(x,x[1:])) for x in T]
 W=[T[0][0],T[0][-1],T[1][-1],T[2][-1]]
 if any(max(a+b for a,b in zip(t,t[1:]))>8 for t in T):return False
 if all(v==1 for v in V) and sum(W)>8:return False
 for C in CYCLES:
    n=sum(bags[i] for i in C)+sum(W[u] for u in {v for i in C for v in K[i]})
    l=sum(V[i] for i in C)
    if l==3:
       if n>8:return False
    elif sum(CE[i] for i in C)>4*n-8 or l%2 and n>9*(l//2):return False
 n=sum(W)+sum(bags)
 if all(sum(V[i] for i in u)!=3 for u in CYCLES[:4]) and sum(CE)>4*n-8:return False
 return sum(CE)+sum(x*(x-1)//2 for x in I.chain(W,*(T0[1:-1] for T0 in T)))<=6*n-12

