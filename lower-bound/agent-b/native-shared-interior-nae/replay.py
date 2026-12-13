"""Replay simultaneous NAE clauses on one actual old rank-nine body."""
from pathlib import Path
from functools import lru_cache
import json,itertools as I
def E(a,b):return min(a,b),max(a,b)
def K(S):return set(I.combinations(sorted(set(S)),2))
def wcheck(n,F,w,k):
 assert len(w)==n and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in F)
def draw(d):
 n=d['n'];F=set(map(tuple,d['edges']));P=[set(map(tuple,q))for q in d['pages']]
 assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and F==P[0]|P[1]
 for W,R in zip(P,d['rot']):
  assert len(R)==n and all(len(x)==len(set(x))for x in R)
  assert {(u,v)for u,z in enumerate(R)for v in z}=={x for a,b in W for x in ((a,b),(b,a))}
  left=set(range(n))
  while left:
   q=min(left);left.remove(q);Z=[q]
   for u in Z:
    for v in R[u]:
     if v in left:left.remove(v);Z.append(v)
   if len(Z)==1:continue
   D={(u,v)for u in Z for v in R[u]};m=len(D)//2;f=0
   while D:
    x=y=min(D);f+=1
    while y in D:
     D.remove(y);u,v=y;A=R[v];y=(v,A[(A.index(u)-1)%len(A)])
    assert y==x
   assert len(Z)-m+f==2
 return F
def partitions(n,w=()):
 if len(w)==n:yield w
 else:
  for p in range(max(w,default=-1)+2):yield from partitions(n,w+(p,))
def main():
 for d in json.loads(Path(__file__).with_name('data.json').read_text()):
  F=draw(d);n=d['n'];m=d['old']['n'];H=set(range(m));R=tuple(sorted(d['ports']));old={e for e in F if set(e)<=H}
  assert old==set(map(tuple,d['old']['edges'])) and m==15 and not K(R)&F
  assert all(K(q)&old for q in I.combinations(sorted(H),3))
  @lru_cache(None)
  def match(S):
   if not S:return 0
   a,*B=S
   return max([match(tuple(B))]+[1+match(tuple(u for u in B if u!=b))for b in B if E(a,b)not in old])
  assert match(tuple(sorted(H)))==6
  wcheck(m,old,d['old']['word'],9)
  # With independence at most 2, 8 colours would require 7 matching pairs.
  # Every advertised triple of shadows collectively touches every old site.
  clauses=[tuple(q)for q in I.combinations(R,3)
           if all(any(E(u,v)in F for v in q)for u in H)]
  assert sorted(clauses)==sorted(map(tuple,d['clauses']))
  J={u:i for i,u in enumerate(R)}
  allowed={p for p in partitions(len(R))if all(len({p[J[u]]for u in q})>=2 for q in clauses)}
  found=set()
  for p,w in d['profiles']:
   p=tuple(p);assert p in allowed and p not in found
   wcheck(n,F,w,9)
   # Examples use the canonical labels directly.
   assert p==tuple(w[u]for u in R)
   found.add(p)
  assert found==allowed
  print(n,len(F),len(clauses),'simultaneous NAE clauses;',len(found),'ordinary-nine port partitions')
if __name__=='__main__':main()
