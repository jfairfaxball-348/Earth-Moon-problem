"""Replay all G25k one-disk-twist pairs using literal nine-colourings.

The two input pages are labelled triangulated spheres. Enumerate every
regluing of either side of each 3-, 4-, or 5-cycle using boundary
symmetries, rejecting duplicate non-boundary edges. Include the unchanged
page. One colour partition covers the Cartesian product of all first and
all second pages on which it is proper. A pair is ruled out only when
covered by at least one literal nine-colouring. No external dependencies.
"""
from collections import Counter
from itertools import combinations, product
from functools import lru_cache
from pathlib import Path
import gzip
import hashlib
import json

def bits(s):
 while s:
  v=s&-s
  s^=v
  yield v.bit_length()-1


def edge(x,y):return (x,y) if x<y else (y,x)
CORE={e for e in combinations(range(11),2) if e[0]<6 or (e[1]-e[0]) in (1,4)}
assert len(CORE)==50

class Layer:
 def __init__(self,faces):
  self.f=list(map(tuple,faces));self.e={}
  for i,f in enumerate(self.f):self.edit(i,f,True)
 def edit(self,i,f,add):
  for a,b in combinations(f,2):
   k=edge(a,b)
   if add:self.e.setdefault(k,set()).add(i)
   else:
    self.e[k].remove(i)
    if not self.e[k]:del self.e[k]
 def check(self,n):
  assert len(self.e)==3*n-6 and len(self.f)==2*n-4
  assert all(len(v)==2 for v in self.e.values())
  # Check connected vertex links and orientability, so the simplicial complex is a connected sphere.
  for v in range(n):
   link={}
   for f in self.f:
    if v in f:
     x,y=(i for i in f if i!=v)
     link.setdefault(x,[]).append(y);link.setdefault(y,[]).append(x)
   assert link and all(len(a)==2 for a in link.values())
   start=next(iter(link));seen={start};stack=[start]
   while stack:
    for x in link[stack.pop()]:
     if x not in seen:seen.add(x);stack.append(x)
   assert len(seen)==len(link)
  orientation={0:1};stack=[0]
  def dir(f,a,b):return 1 if f[(f.index(a)+1)%3]==b else -1
  while stack:
   i=stack.pop()
   for a,b in combinations(self.f[i],2):
    j=next(j for j in self.e[edge(a,b)] if j!=i)
    sign=-orientation[i]*dir(self.f[i],a,b)*dir(self.f[j],a,b)
    if j in orientation:assert orientation[j]==sign
    else:orientation[j]=sign;stack.append(j)
  assert len(orientation)==len(self.f)



def cycles(L,k):
 N={u:set()for e in L.e for u in e}
 for u,v in L.e:N[u].add(v);N[v].add(u)
 def rec(P):
  if len(P)==k:
   if P[0]in N[P[-1]]and P[1]<P[-1]:yield P
   return
  for v in sorted(N[P[-1]]):
   if v>P[0] and v not in P:yield from rec((*P,v))
 for u in sorted(N):yield from rec((u,))

def twists(L,kmax):
 E=set(L.e);Q=[[]for _ in L.f]
 for e,s in L.e.items():
  a,b=sorted(s);Q[a].append((b,e));Q[b].append((a,e))
 seen=set();O=[]
 for k in range(3,kmax+1):
  for P in cycles(L,k):
   B={edge(P[i],P[(i+1)%k])for i in range(k)};live={0};W=[0]
   while W:
    a=W.pop()
    for b,e in Q[a]:
     if e in B or b in live:continue
     live.add(b);W.append(b)
   if len(live)==len(L.f):continue
   sides=(live,set(range(len(L.f)))-live)
   assert all(len(L.e[e]&s)==1 for e in B for s in sides)
   for S in sides:
    J={e for e,V in L.e.items()if V&S}
    outside=E-(J-B)
    for inc,off in product((1,-1),range(k)):
     perm={u:P[(off+inc*i)%k]for i,u in enumerate(P)}
     def ev(e):return edge(*(perm.get(u,u)for u in e))
     J1={ev(e)for e in J}
     if J1&outside!=B:continue
     gone=frozenset(J-J1);added=frozenset(J1-J)
     if not gone or len(gone)!=len(added)or(gone,added)in seen:continue
     seen.add((gone,added))
     O.append((gone,added,tuple(sorted(S)),perm,P))
 return O




def main():
 root=Path(__file__).resolve().parent
 q=json.loads((root/"g25_disk_twist_input.json").read_text())
 n=q["n"];assert n==25
 W=list(combinations(range(n),2));ix={e:i for i,e in enumerate(W)}
 def sig(E):return sum(1<<ix[e]for e in E)
 A=[]
 for source in q["faces"]:
  assert all(len(T)==3 and len(set(T))==3 and all(0<=u<n for u in T)for T in source)
  assert len({tuple(sorted(T))for T in source})==len(source)
  L=Layer(source);L.check(n);b=sig(L.e)
  A.append([b]+[(b&~sig(r))|sig(s)for r,s,*_ in twists(L,5)])
 assert list(map(len,A))==q["options"]==[3316,3632]
 assert hashlib.sha256(repr(A).encode()).hexdigest()==q["digest"]
 N0,N1=map(len,A)
 data=gzip.decompress((root/"g25_disk_twist_ranks.gz").read_bytes())
 assert hashlib.sha256(data).hexdigest()==q["rank_sha256"]
 assert len(data)==8*q["count"]==676816
 # Column-major incidence; maintain the transpose of the original
 # candidate rectangle ledger, one mask of first pages per second page.
 I=[[0]*len(W)for _ in A]
 for k in range(2):
  for j,h in enumerate(A[k]):
   for e in bits(h):I[k][e]|=1<<j
 left=[(1<<N0)-1]*N1;alive=(1<<N1)-1
 @lru_cache(None)
 def tails(r,k):
  if not r:return 1
  return k*tails(r-1,k)+(tails(r-1,k+1)if k<9 else 0)
 for i in range(0,len(data),8):
  x=int.from_bytes(data[i:i+8],"little")
  assert x<tails(n,0)
  used=0;cols=[[]for _ in range(9)]
  for u in range(n):
   b=tails(n-u-1,used)
   if x<b*used:
    j,x=divmod(x,b)
   else:
    x-=b*used;j=used;used+=1
   assert 0<=j<9
   cols[j].append(u)
  assert not x
  r=s=0
  for S in cols:
   for e in combinations(S,2):
    p=ix[e];r|=I[0][p];s|=I[1][p]
  for j in bits(alive&~s):
   left[j]&=r
   if not left[j]:alive^=1<<j
 assert not alive and not any(left)
 print("all",N0*N1,"labelled page pairs covered by",q["count"],"proper nine-colourings")

if __name__=="__main__":
 main()
