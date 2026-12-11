"""Reconstruct the full boundary of A's real two-exit gate from exact matching."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import gzip,json,sys
D=Path('A11000')

def partitions(n):
 def f(w,m):
  if len(w)==n:yield w;return
  for v in range(m+2):yield from f(w+(v,),max(m,v))
 return f((0,),0)

def projection(n,E,mark):
    root=mark[0]
    body=set(range(n))-set(mark)
    assert n==20 and len(body)==15
    assert all(tuple(sorted((u,root)))in E for u in body)
    assert all(any(f in E for f in combinations(x,2))for x in combinations(sorted(body),3))
    old=sorted(body)
    pairs=[e for e in combinations(old,2)if e not in E]
    classes=[(u,)for u in old]+pairs
    @lru_cache(None)
    def cmatch(S):
     if not S:return ()
     a,*T=S
     for b in T:
      if (a,b)in E:continue
      chosen=cmatch(tuple(c for c in T if c!=b))
      if chosen is not None:return ((a,b),)+chosen
     return None
    @lru_cache(None)
    def near(S):
     for a in S:
      q=cmatch(tuple(b for b in S if a!=b))
      if q is not None:return ((a,),)+q
     return None
    def match(ch,need):
     W=[]
     for ids in ch:
      classlist=[Q for Q in classes if all(tuple(sorted((u,r))) not in E for u in Q for r in ids)]
      W.append((len(classlist),ids,classlist))
     if any(not el[2]for el in W):return None
     W.sort(key=lambda x:x[0])
     def go(i,U,ss,A):
      if i==len(W):
       S=tuple(sorted(body-U));T=cmatch(S)if ss else near(S)
       if T is not None and len(T)+len(A)==8:return A,T
       return None
      _,ss0,O=W[i]
      for q in O:
       if len(q)==1 and ss:continue
       if U.intersection(q):continue
       z=go(i+1,U|set(q),ss+int(len(q)==1),A+[(ss0,q)])
       if z is not None:return z
      return None
     return go(0,set(),0,[])
    out={}
    for w in partitions(len(mark)):
     if any(w[i]==w[j]and tuple(sorted((mark[i],mark[j])))in E for i,j in combinations(range(len(mark)),2)):continue
     x=[tuple(mark[i]for i,c in enumerate(w)if c==j)for j in range(1,max(w)+1)]
     out0=match(x,8)
     if out0 is None:continue
     C0,T=out0
     W=[-1]*n
     for i,c in enumerate(w):
      if c==0:W[mark[i]]=0
     for k,(Z,Q)in enumerate(C0,1):
      for u in Z+Q:W[u]=k
     for k,Q in enumerate(T,len(C0)+1):
      for u in Q:W[u]=k
     assert min(W)==0 and max(W)==8 and all(W[u]!=W[v]for u,v in E)
     out[w]=W
    return out

