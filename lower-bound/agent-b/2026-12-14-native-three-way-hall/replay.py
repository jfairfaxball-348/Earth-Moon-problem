"""Verify the two drawn rank-nine cores and the genuine joint cut."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
def e(a,b):return tuple(sorted((a,b)))
def rotations(P,R,n):
 assert len(R)==n and { (u,v) for u,N in enumerate(R) for v in N} == {(a,b) for x,y in P for a,b in ((x,y),(y,x))}
 assert all(len(set(r))==len(r) for r in R)
 U=set(range(n));D={(a,b) for a,N in enumerate(R) for b in N}
 while U:
  S={min(U)};Q=list(S);f=0
  for v in Q:
   for u in R[v]:
    if u not in S:S.add(u);Q.append(u)
  U-=S
  if len(S)==1:continue
  for a in S:
   for b in R[a]:
    if (a,b) not in D:continue
    f+=1;t=(a,b);x,y=t
    while (x,y) in D:
     D.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
    assert (x,y)==t
  assert len(S)-sum(len(R[v])for v in S)//2+f==2
 assert not D
def words(V,E,k,K):
 I={v:i for i,v in enumerate(V)};n=len(V);nei=[[]for v in V]
 for u,v in E:nei[I[u]].append(I[v]);nei[I[v]].append(I[u])
 yes=(1<<k)-1;allow=[yes]*n;w=[-1]*n;assigned=0
 K=list(K);assert len(K)<=k and all(e(*uv) in E for uv in combinations(K,2))
 for c,v in enumerate(K):
  i=I[v];w[i]=c;assigned|=1<<i
  for j in nei[i]:allow[j]&=~(1<<c)
 def dfs(S):
  U=((1<<n)-1)^S
  if not U:yield tuple(w);return
  i=-1;T=U;hit=10000
  while T:
   b=T&-T;T-=b;j=b.bit_length()-1
   h=allow[j].bit_count()*n - len(nei[j])
   if h<hit:i=j;hit=h
  A=allow[i]
  while A:
   b=A&-A;A-=b;w[i]=b.bit_length()-1
   L=[j for j in nei[i] if not(S>>j&1) and allow[j]&b]
   for j in L:allow[j]^=b
   yield from dfs(S|(1<<i))
   for j in L:allow[j]^=b
  w[i]=-1
 yield from dfs(assigned)
def clique(V,E):
 for k in reversed(range(1,min(9,len(V))+1)):
  for s in combinations(V,k):
   if all(e(*uv) in E for uv in combinations(s,2)):return s
def main():
 import sys
 d=json.loads(Path(sys.argv[1]).read_text());n=d['n'];k=d['roots']
 E={tuple(uv)for uv in d['edges']};assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
 P=[{tuple(uv)for uv in p}for p in d['pages']]
 assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E
 for p,r in zip(P,d['rot']):rotations(p,r,n)
 w=d['word9'];assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
 F={z for z in E if z[1]<k};assert F=={tuple(uv)for uv in d['root_edges']}
 assert n==k+3 and set(combinations(range(k,n),2))<=E
 Q=next(q for q in combinations(range(k),8)if set(combinations(q,2))<=F)
 assert next(words(list(range(k)),F,8,Q),None) is None
 a=d['old_word'];assert len(a)==k and all(0<=c<9 for c in a) and all(a[u]!=a[v]for u,v in F)
 L=[set(range(9))-{a[u]for u in range(k)if (u,v)in E}for v in range(k,n)]
 assert all(L) and len(set.union(*L))==2 and all(len(A|B)>=2 for A,B in combinations(L,2))
 print('exact nine, old edges',len(F),'pages',list(map(len,P)),'triple-only lists',L,'clique pin',Q)
 assert all(sum((u,v)in E for u in range(k))==7 for v in range(k,n))
 T=Counter()
 for a in words(list(range(k)),F,9,Q):
  H=[{a[u]for u in range(k)if (u,v)in E}for v in range(k,n)]
  T['triple-only' if len(H[0])==7 and H[0]==H[1]==H[2] else 'extend']+=1
 assert all(T[z]>0 for z in ('triple-only','extend'))
 print(dict(T),sum(T.values()))
if __name__=='__main__':main()
