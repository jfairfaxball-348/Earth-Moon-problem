"""Portable replay of the 17-marker clique compensation profile."""
import json,itertools as I
from pathlib import Path
from functools import lru_cache
from rotation_replay import verify_pages,edge

def ind(A,S,k):
 if k==0:return ()
 while S.bit_count()>=k:
  t=S&-S;S^=t;u=t.bit_length()-1
  q=ind(A,S&~A[u],k-1)
  if q is not None:return (u,*q)
 return None

def nine(E,w,n):
 return len(w)==n and all(isinstance(a,int)and 0<=a<9 for a in w)and all(w[a]!=w[b]for a,b in E)

def check(d):
 n=d['n'];E=verify_pages(d);M=set(d['marked17']);Y=set(d['rebate_clique']);X=set(d['wide_sites']);A=[0]*n
 assert len(M)==17 and Y and Y<=M and X<=M-Y and all(q in E for q in I.combinations(sorted(Y),2))
 for u,v in E:A[u]|=1<<v;A[v]|=1<<u
 z=sum(1<<v for v in M);U=((1<<n)-1)^z
 assert ind(A,z,3)is None and nine(E,d['escape9'],n)
 r=tuple(d['reserve']);assert r in set(map(tuple,d['pages'][d['reserve_owner']]))
 p=d.get('rank9_before')
 if p is not None:assert nine(E-{r},p,n)and p[r[0]]==p[r[1]]
 D={};T={}
 for q in [*((u,)for u in sorted(M)),*(q for q in I.combinations(sorted(M),2)if q not in E)]:
  S=U
  for u in q:S&=~A[u]
  i=0
  while ind(A,S,i+1)is not None:i+=1
  D[q]=i;T[q]=2 if len(q)==2 and set(q)&Y else 4 if set(q)<=X else 3
 @lru_cache(None)
 def can(mask):
  if not mask:return True
  u=mask&-mask;mask^=u;a=u.bit_length()-1;c=mask
  while c:
   v=c&-c;c^=v;b=v.bit_length()-1
   if (a,b)in D and can(mask^v):return True
  return False
 for q in D:
  k=z
  for u in q:k^=1<<u
  v=can(k)if len(q)==1 else any(can(k^(1<<u))for u in M-set(q))
  if v:assert D[q]<=T[q]
 @lru_cache(None)
 def scores(mask):
  if not mask:return 0,0
  a=mask&-mask;u=a.bit_length()-1;mask^=a;o=mask;d,t=-1000,-1000
  while o:
   b=o&-o;o^=b;v=b.bit_length()-1
   if (u,v)not in D:continue
   p,q=scores(mask^b);d=max(d,p+D[u,v]);t=max(t,q+T[u,v])
  return d,t
 B=[(D[u,]+scores(z^(1<<u))[0],T[u,]+scores(z^(1<<u))[1])for u in M]
 c=max(a for a,b in B);b=max(b for a,b in B)
 assert c==d['max_exterior_capacity']and b==d['profile_bound']and c<=b
 print('native clique compensation',n,list(map(len,d['pages'])),'actual capacity',c,'profile ceiling',b)
 return {p for p in E if set(p)<=M},M,Y,X,r,d['reserve_owner']
if __name__=='__main__':
 D=json.loads(Path(__file__).with_name('certificate.json').read_text())
 for Q in D.values():
  first=check(Q[0]);n=Q[0]['n']
  for d in Q[1:]:
   assert check(d)==first and d['n']==n+1;n+=1
