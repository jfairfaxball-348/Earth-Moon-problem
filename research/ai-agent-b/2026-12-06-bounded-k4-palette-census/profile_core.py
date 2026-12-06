"""Enumerate bounded K4 terminal profiles with per-thread Pareto-relaxed geometry."""
import argparse,collections,functools,itertools as I,json,time
from pathlib import Path
from palette_core import K,CYCLES,data,controls,master,literal,path_int

@functools.lru_cache(maxsize=None)
def pool(a,b):
 k=9;h=min(a,b);g=max(0,a+b-k)
 out={};D={(a,0):[(0,()),(0,())]}
 for ll in range(1,2*h):
  r=ll//2
  for (v,B),z in D.items():
   if v+b>8:continue
   I0=(g,min(h,r*k-B)) if ll%2 else (max(g,a+b+B-r*k),h)
   if I0==(g,h):continue
   assert I0[0]<=I0[1] and path_int((a,*z[0][1],b),k)==I0
   w=out.setdefault(I0,[(100000,()),(100000,())])
   for j,(score,Q) in enumerate(z):
      if (score+v*b,Q)<w[j]:w[j]=(score+v*b,Q)
  N={}
  for (v,B),z in D.items():
   for u in range(1,9-v):
      w=N.setdefault((u,B+u),[(100000,()),(100000,())])
      for j,(score,Q) in enumerate(z):
        delta=(v*u-4*u,u*(u-1)//2+v*u-6*u)[j]
        o=(score+delta,Q+(u,))
        if o<w[j]:w[j]=o
  D=N
 return tuple((v,*w) for v,w in sorted(out.items()))

def serial(a,b,c,I,J):
 p,q=I;r,s=J
 return (max(0,a+b-9,p+r-c,a+b+c-9-q-s),min(a,b,a-p+s,b+q-r))
def intersect(A,B):return max(A[0],B[0])<=min(A[1],B[1])

def chamber(W,st,T,emit):
 P=[pool(W[u],W[v]) for u,v in K]
 if not all(P):return True
 Z=[None]*6;order=(0,1,3,2,4,5)
 completed=[]
 for t,j in enumerate(order):
    fixed=set(order[:t+1])
    completed.append([X for X in CYCLES if j in X and set(X)<=fixed])
 lim0=4*sum(W)-8
 lim1=6*sum(W)-12-sum(w*(w-1)//2 for w in W)
 rest=[sum(min(v[2][0] for v in P[j]) for j in order[t:]) for t in range(7)]
 def pattern(X):
    # recover the cyclic route by walking its edge set
    M=collections.defaultdict(list)
    for k in X:
       u,v=K[k];M[u].append(v);M[v].append(u)
    a=min(M);v=[a,min(M[a])]
    while len(v)<len(M):
       w=next(x for x in M[v[-1]] if x!=v[-2]);v.append(w)
    return v
 C={X:pattern(X) for X in CYCLES}
 def legal(Q):
    V=[Z[i][0] for i in Q];H=C[Q];total=sum(W[x] for x in H)
    if all(v==(0,0) for v in V) and len(Q)==3:
       if total>8:return False
    elif sum(Z[i][1][0] for i in Q)>4*total-8:return False
    def get(u,v):return Z[K.index(tuple(sorted((u,v))))][0]
    i,j,k=H[:3];s=serial(W[i],W[k],W[j],get(i,j),get(j,k))
    if len(H)==3:return intersect(s,get(i,k))
    l=H[3];return intersect(s,serial(W[i],W[k],W[l],get(i,l),get(l,k)))
 def visit(t,euler):
    if time.monotonic()>T-.5:return False
    if t==6:
       if not any(all(Z[i][0]==(0,0) for i in Q) for Q in CYCLES[:4]) and sum(z[1][0] for z in Z)>lim0:
          st['total_cross_bound']+=1;return True
       st['palettes_called']+=1
       if master(9,W,tuple(z[0] for z in Z)):
          st['nine_feasible']+=1;return True
       st['non9_profiles']+=1
       emit(W,list(Z));return True
    k=order[t]
    for z in P[k]:
       if euler+z[2][0]+rest[t+1]>lim1:st['euler_prefix']+=1;continue
       Z[k]=z
       if not all(legal(Q) for Q in completed[t]):st['cycle_prefix']+=1;continue
       if not visit(t+1,euler+z[2][0]):return False
    return True
 return visit(0,0)

