"""Standalone standard-library certificate replay."""
import json,itertools as it,sys
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('compact-32-141.json')
q=json.loads(p.read_text());n=q['n'];P=[set(map(tuple,A)) for A in q['pages']];E=P[0]|P[1]
assert n==32 and len(E)==141 and list(map(len,P))==[71,70] and not P[0]&P[1]
assert all(0<=u<v<n for u,v in E)
def edge(u,v):return tuple(sorted((u,v)))
for A,R in zip(P,q['rotations']):
 D={(u,v) for u,L in enumerate(R) for v in L};assert len(R)==n and len(D)==sum(map(len,R))==2*len(A)
 assert {edge(u,v) for u,v in D}==A and all(u!=v and (v,u) in D for u,v in D)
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
G=q['groups'];assert len(G)==6 and len(set(it.chain.from_iterable(G)))==12 and all(edge(*g) not in E for g in G)
def word(w,k):assert len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v] for u,v in E)
word(q['eight'],8)
assert set(map(int,q['exact_words']))==set(range(63))
for s,w in q['exact_words'].items():
 word(w,9);assert int(s)==sum((w[u]==w[v])<<i for i,(u,v) in enumerate(G))
rep={v:u for u,v in G};V=sorted({rep.get(u,u) for u in range(n)});M=[V.index(rep.get(u,u)) for u in range(n)];assert M==q['quotient_map'] and len(V)==26
F={edge(M[u],M[v]) for u,v in E};assert len(F)==141 and all(u<v for u,v in F)
W=q['weights'];assert len(W)==26 and set(W)=={1,2} and sum(W)==28 and q['capacity']==3
count=0
for k in range(1,5):
 for S in it.combinations(range(26),k):
  if sum(W[u] for u in S)>3:
   assert any(e in F for e in it.combinations(S,2));count+=1
assert 9*3<sum(W)
K=q['quotient_clique'];assert len(set(K))==9 and set(it.combinations(sorted(K),2))<=F
w=q['quotient_ten'];assert len(w)==26 and all(0<=c<10 for c in w) and all(w[u]!=w[v] for u,v in F)
print('verified: 32/141, 71+70 planar; 63 exact allowed masks; all-six forbidden (28>27); 26/141 quotient exact ten, contains K9; overweight subsets checked:',count)
