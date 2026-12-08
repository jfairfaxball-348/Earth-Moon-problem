"""Standard-library exact replay, no LP or SAT dependency."""
import json,itertools as it
from pathlib import Path
from fractions import Fraction
root=Path(__file__).parent
def edge(u,v):return tuple(sorted((u,v)))
def projection(q):
 m=q.get('map',q.get('quotient_map'))
 return {edge(m[u],m[v]) for p in q['pages'] for u,v in p}
def sets(n,E,clique=False):
 def rec(I,start):
  yield I
  for u in range(start,n):
   if all((edge(u,v) in E)==clique for v in I):
    yield from rec(I+(u,),u+1)
 return rec((),0)
def rotation(n,P,R):
 assert len(R)==n
 D={(u,v) for u,L in enumerate(R) for v in L}
 assert len(D)==sum(map(len,R))==2*len(P)
 assert {edge(u,v) for u,v in D}==P
 assert all((v,u) in D for u,v in D)
 unseen=set(range(n))
 while unseen:
  C=[unseen.pop()]
  for u in C:
   for v in R[u]:
    if v in unseen:unseen.remove(v);C.append(v)
  L={(u,v) for u in C for v in R[u]};m=len(L)//2;f=int(m==0)
  while L:
   a=b=min(L)
   while b in L:
    L.remove(b);u,v=b;b=(v,R[v][(R[v].index(u)+1)%len(R[v])])
   assert a==b;f+=1
  assert len(C)-m+f==2
def cover(c,E):
 d=c['d'];terms=c['terms']
 assert all(a>0 and all(edge(u,v) not in E for u,v in it.combinations(I,2)) for I,a in terms)
 assert all(sum(a for I,a in terms if u in I)==d for u in range(26))
 assert Fraction(sum(a for I,a in terms),d)==Fraction(28,3)
def rank2(A):
 r=0
 for j in range(26):
  p=next((i for i in range(r,len(A)) if A[i]>>j&1),None)
  if p is None:continue
  A[r],A[p]=A[p],A[r]
  for i in range(r+1,len(A)):
   if A[i]>>j&1:A[i]^=A[r]
  r+=1
 return r
old=json.loads((root.parent/'2026-12-08-six-way-weighted-relay'/'compact-32-141.json').read_text())
O=projection(old)
for name in ('relay.json','relay-six.json'):
 q=json.loads((root/name).read_text());n=q['n'];P=[{tuple(e) for e in p} for p in q['pages']]
 assert all(len(p)==len(raw) for p,raw in zip(P,q['pages']))
 assert len(P[0]|P[1])==143 and not P[0]&P[1]
 assert all(0<=u<v<n for u,v in P[0]|P[1])
 for p,R in zip(P,q['rotations']):rotation(n,p,R)
 F=projection(q);W=q['weights'];G=q['groups'];m=q['map']
 assert len(F)==143 and all(0<=u<v<26 for u,v in F)
 assert len(W)==26 and sum(W)==28 and min(W)>0
 assert max(sum(W[u] for u in I) for I in sets(26,F))==3
 assert max(map(len,sets(26,F,True)))==8
 assert all(m[u]==m[v] and edge(u,v) not in P[0]|P[1] for u,v in G)
 assert len(q['exact_words'])==(1<<len(G))-1
 for s,w in enumerate(q['exact_words']):
  assert len(w)==n and all(0<=x<9 for x in w)
  assert all(w[u]!=w[v] for u,v in P[0]|P[1])
  assert s==sum((w[u]==w[v])<<i for i,(u,v) in enumerate(G))
 w=q['ten'];assert len(w)==26 and all(0<=x<10 for x in w) and all(w[u]!=w[v] for u,v in F)
 cover(q['new_optimal_cover'],F)
 for c in q['original_optimal_covers']:cover(c,O)
 assert rank2([sum(1<<u for u in I) for c in q['original_optimal_covers'] for I,a in c['terms']])==26
 print(name,n,len(F),list(map(len,P)),len(q['exact_words']),'allowed masks; exact fractional 28/3 quotient, clique 8')
print('Original dual optimum unique: positive-cover tight rows have rank 26 modulo 2.')
