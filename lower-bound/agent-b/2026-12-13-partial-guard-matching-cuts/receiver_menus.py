from itertools import product
from functools import lru_cache
def e(u,v):return tuple(sorted((u,v)))
def old_matchings(V,H):
 @lru_cache(None)
 def solve(V):
  if not V:return ((),)
  u=min(V)
  return tuple(((u,v),)+q for v in sorted(V-{u})if e(u,v)not in H for q in solve(V-{u,v}))
 for u in sorted(V):
  for M in solve(frozenset(V)-{u}):
   yield (*M,(u,))
def profile(E,old,guard,marks,menu):
 S=[{u for u in old if e(u,v)in E}for v in marks]
 G=[{j for j,u in enumerate(guard)if e(u,v)not in E}for v in marks]
 K=[(a,b)for a,v in enumerate(marks)for b,w in enumerate(marks[:a])if e(v,w)in E]
 ordinary=0;bits=set();single=set();escape=None
 for M in menu:
  L=[[i for i,q in enumerate(M)if not S[j]&set(q)]+[len(M)+i for i in G[j]]for j in range(len(marks))]
  ok=False
  for Q in product(*L):
   if any(Q[a]==Q[b]for a,b in K):continue
   ok=True;bits.add(''.join(str(int(v>=len(M)))for v in Q));single.add(M[-1][0])
   if escape is None:
    w={v:i for i,a in enumerate(M)for v in a}
    w.update({u:len(M)+i for i,u in enumerate(guard)});w.update(dict(zip(marks,Q)))
    escape=tuple(w[u]for u in sorted(w))
  ordinary+=int(ok)
 return ordinary,sorted(bits),sorted(single),escape
