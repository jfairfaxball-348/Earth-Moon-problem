"""Exact portable nine-colour test for alpha<=3 with more than twice the target order."""
import itertools as I,functools
from collections import Counter

def solve(n,edges,k=9,full=False):
 assert 2*k<n<=3*k
 V=set(range(n));D=edges
 A=[0]*n;N=[set()for _ in range(n)]
 for a,b in D:
  assert 0<=a<b<n
  N[a].add(b);N[b].add(a);A[a]|=1<<b;A[b]|=1<<a
 ALL=(1<<n)-1
 Bt=[ALL^((1<<u)|A[u])for u in range(n)]
 def bits(m):
  while m:
   a=m&-m;m^=a;yield a.bit_length()-1
 @functools.lru_cache(None)
 def match(m):
  if m==0:return (1,[])
  if m.bit_count()&1:return (0,None)
  a=min(bits(m),key=lambda u:(Bt[u]&m).bit_count());Q=m^(1<<a)
  count=0;w=None
  for b in bits(Bt[a]&Q):
   t,u=match(Q^(1<<b));count+=t
   if u is not None and w is None:w=[(a,b),*u]
  return count,w
 T=[tuple(r)for r in I.combinations(sorted(V),3)if not any(f in D for f in I.combinations(r,2))]
 if any(Bt[a]&Bt[b]&Bt[c] for a,b,c in T):raise ValueError('Independence number at least four')
 shift=n-2*k;stats=Counter();words={}
 for t in range(shift,(n+shift)//4+1):
  s=t-shift
  for S in I.combinations(sorted(V),s):
   M={u for u in V if all(u in N[v]for v in S)}
   if len(M)<3*t or any(f not in D for f in I.combinations(S,2)):continue
   opts=[(q,sum(1<<u for u in q))for q in T if all(u in M for u in q)]
   stats[t,'singleton cliques with sufficient neighborhood']+=1
   def grow(left,j,L):
    if len(L)==t:
     stats[t,'canonical triple sets tested']+=1
     p,Q=match(left)
     if p:
      stats[t,'canonical partitions']+=p
      if t not in words:words[t]=[(u,)for u in S]+list(L)+Q
     return
    for i in range(j,len(opts)):
     U,b=opts[i]
     if b&left==b:grow(left^b,i+1,[*L,U])
   grow(ALL^sum(1<<u for u in S),0,[])
  if t in words and not full:break
 return words,stats

