# Independent exact replay of the final 164 K7 degree profiles.
# Generate row multisets by treating repeated rows as a single multiplicity.
# Exact list-coloring via color-class cover DP, including edge-deletion tests.
from functools import lru_cache
from itertools import combinations
from collections import Counter
import sys
from joint_support import read
N=10; ALL=1023; CC=127
def assignments(c):
 rows=[x for x in range(1,ALL+1) if x.bit_count()<=2 and all(c[i] for i in range(N) if x>>i&1)]
 def rec(rem,start,slots,rs):
  if sum(rem)<slots or sum(rem)>2*slots or max(rem)>slots:return
  if not slots:
   if not any(rem):yield tuple(rs)
   return
  for at in range(start,len(rows)):
   x=rows[at];inds=[i for i in range(N) if x>>i&1]
   cap=min(slots,*(rem[i] for i in inds))
   for t in range(1,cap+1):
    nr=tuple(r-(t if i in inds else 0) for i,r in enumerate(rem))
    yield from rec(nr,at+1,slots-t,rs+[x]*t)
 yield from rec(tuple(c),0,7,[])
def colorable(f,forbid,S=None):
 if S is None:S=ALL
 independent=[0]
 for i in range(N):
  independent += [x|(1<<i) for x in independent if not x&f[i]]
 allowed=[sum(1<<i for i in range(N) if not forbid[i]>>j&1) & S for j in range(7)]
 # All 7 colors are distinguishable only by allowed sets; sort by size.
 allowed.sort(key=int.bit_count)
 choices=[[x for x in independent if x&a==x] for a in allowed]
 suffix=[0]*8
 for j in range(6,-1,-1):suffix[j]=suffix[j+1]|allowed[j]
 @lru_cache(None)
 def cover(j,remain):
  if not remain:return True
  if j==7 or remain&~suffix[j]:return False
  return any(cover(j+1,remain^x) for x in choices[j] if x&remain==x)
 return cover(0,S)
def k8(f,col):
 for S in range(1,ALL+1):
  if all((f[i]&S).bit_count()==S.bit_count()-1 for i in range(N) if S>>i&1):
   common=127
   for i in range(N):
    if S>>i&1:common&=col[i]
   if S.bit_count()+common.bit_count()>=8:return True
 return False
def noncritical(f,col,rows):
 # A non-7-colorable graph need not be edge-critical.
 # Try actual edge deletion, not the primary check's structural pruning.
 for i in range(N):
  for j in range(7):
   if col[i]>>j&1:
    a=col.copy();a[i]^=1<<j
    if not colorable(f,a):return ('CS',i,j)
  for j in range(i+1,10):
   if f[i]>>j&1:
    b=f.copy();b[i]^=1<<j;b[j]^=1<<i
    if not colorable(b,col):return ('SS',i,j)
 for i in range(7):
  for j in range(i+1,7):
   # C-i,C-j share color i; freed color j is available to every S vertex.
   a=[(v&~(1<<j))|((1<<i) if v&(1<<j) else 0) for v in col]
   if not colorable(f,a):return ('CC',i,j)
 return None
stats=Counter()
for line in sys.stdin:
 g,ef,D,C=line.split();ef,D,C=map(int,(ef,D,C));h,q,a=read(g);N=h;ALL=(1<<N)-1
 f=[ALL^a[i]^(1<<i) for i in range(N)]
 c=[a[i].bit_count()+8-N+(D>>i&1) for i in range(N)]
 assert sum(c)==C
 stats['profiles']+=1
 for rows in assignments(c):
  stats['row_multisets']+=1
  col=[sum(1<<j for j in range(7) if rows[j]>>i&1) for i in range(N)]
  if colorable(f,col):stats['7_colored']+=1;continue
  if k8(f,col):stats['K8']+=1;continue
  edge=noncritical(f,col,rows)
  if edge:stats['not_edge_critical']+=1;continue
  print('UNRESOLVED',g,ef,D,C,rows,flush=True);stats['UNRESOLVED']+=1
print(dict(stats))
