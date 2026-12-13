"""Check a K8-free biplanar 25-vertex floor and its exact old triple-factor support."""
import json,itertools as I
from pathlib import Path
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

from functools import lru_cache
d,=json.loads(Path(__file__).with_name('graphs.json').read_text()); F=draw(d)
n=d['n']; H=range(24); G={e for e in F if e[1]<24}; X={u for u,v in F if v==24}
assert n==25 and len(F)==123 and list(map(len,d['pages']))==[62,61]
assert len(G)==114 and len(X)==9 and sorted(X)==d['old_contacts']
assert all(K(t)&F for t in I.combinations(range(n),4))
assert all(K(t)&G or X.intersection(t) for t in I.combinations(H,3))
# No literal 8-clique on the whole graph (including any with the new site).
A=[{u for u in range(n) if E(u,v) in F}for v in range(n)]
def clique(U,k):
 if not k:return True
 while len(U)>=k:
  v=min(U);U.remove(v)
  if clique(U&A[v],k-1):return True
 return False
assert not clique(set(range(n)),8) and clique(set(range(n)),7)
wcheck(n,F,d['word9'],9)
T=[sum(1<<v for v in t) for t in I.combinations(range(n),3) if not K(t)&F]
assert len(T)==d['old_independent_triples']==357
B=[[t for t in T if t>>v&1]for v in range(n)]
@lru_cache(None)
def factor(U):
 if not U:return True
 L=min(([t for t in B[v]if (U&t)==t]for v in range(n)if U>>v&1),key=len)
 return any(factor(U^t)for t in L)
P=[v for v in range(n)if factor(((1<<n)-1)^(1<<v))]
assert P==d['singleton_support']
# Independence exactly three and 25 > 8*3 show that nine colours are required.
print('25/123, pages 62+61, exact nine, K8-free; exact 24-site factor deletions:',P)
