"""Exact old pair compatibility from maximal independent-class recursion."""
from functools import lru_cache
def allpairs(U,E,lists):
 n=len(U);All=(1<<n)-1;A=[0]*n;J={u:i for i,u in enumerate(U)}
 for u,v in E:i,j=J[u],J[v];A[i]|=1<<j;A[j]|=1<<i
 S={}
 def visit(s,ban,R):
  if s:S[s]=ban
  while R:
   b=R&-R;R-=b;i=b.bit_length()-1;visit(s|b,ban|A[i],R&~A[i])
 visit(0,0,All)
 @lru_cache(None)
 def rec(R,k):
  if R.bit_count()<=k:return True
  if k==1:return R in S
  if k==0:return False
  u=max((u for u in range(n)if R>>u&1),key=lambda u:(A[u]&R).bit_count())
  return any(rec(R^s,k-1)for s,b in S.items()if s>>u&1 and s&R==s and not(R&~(s|b)))
 assert rec(All,8)and not rec(All,7)
 D=[sum(1<<J[u]for u in p)for p in lists]
 return {(x,y)for x in S if x&D[0]==x for y in S if y&D[1]==y and not x&y and rec(All^(x|y),6)}
