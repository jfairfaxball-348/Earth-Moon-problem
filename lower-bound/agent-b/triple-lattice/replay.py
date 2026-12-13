"""Replay a native rank-nine floor via parity of independent triples."""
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

d=json.loads(Path(__file__).with_name('graph.json').read_text());F=draw(d)
n=d['n'];V=list(range(n));S=set(d['marks']);U=set(V)-S
assert n==24 and len(F)==111 and len(S)==17 and len(U)==7 and K(U)<=F
assert all(K(w)&F for w in I.combinations(V,4))
triples=[x for x in I.combinations(V,3)if not K(x)&F]
assert len(triples)==328 and all(len(S.intersection(x))%2==0 for x in triples)
wcheck(n,F,d['word9'],9)
# A proper eight-word would be eight independent triples; each is even on S.
# Their union cannot have the recorded odd 17 marks.
print('24/111, actual disjoint planar layers, exact nine by odd mark parity')
