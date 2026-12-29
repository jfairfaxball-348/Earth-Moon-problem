#!/usr/bin/env python3
# All 7-colour partitions of classified J13 e43.
import itertools as I
from collections import Counter
n=13;A=tuple(range(4));B=tuple(range(4,7));C=tuple(range(8,11));D=(11,12);w=(7,)
E=set()
for X in (A,B,C,D):E.update(I.combinations(X,2))
for X,Y in ((A,D),(A,w),(B,C),(B,w),(C,D)):E.update(tuple(sorted((x,y))) for x in X for y in Y)
assert len(E)==43
adj=[sum(1<<v for v in range(n) if tuple(sorted((u,v))) in E) for u in range(n)]
o=sorted(range(n),key=lambda u:-adj[u].bit_count())
P=[];col=[0]*7
def rec(k,u):
 if k==n:P.append(tuple(col));return
 v=o[k]
 for j in range(min(7,u+1)):
  if not adj[v]&col[j]:
   col[j]|=1<<v;rec(k+1,max(u,j+1));col[j]^=1<<v
rec(0,0)
assert len(P)==1728
cliques=[sum(1<<v for v in S) for S in I.combinations(range(n),6) if all(p in E for p in I.combinations(S,2))]
print('partitions',len(P),'K6s',len(cliques))
for k in (6,7,8):
 cnt=Counter();examples={}
 for S in I.combinations(range(n),k):
  M=sum(1<<v for v in S)
  if any(t&M==t for t in cliques):continue
  m=min(sum(bool(t&M) for t in p) for p in P)
  cnt[m]+=1;examples.setdefault(m,S)
 print(k,dict(sorted(cnt.items())),examples)
