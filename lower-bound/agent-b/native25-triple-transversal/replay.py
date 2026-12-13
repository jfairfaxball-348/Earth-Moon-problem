"""Replay the actual order-25 triple-transversal construction."""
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
assert d['n']==25 and len(F)==118
H=set(range(24));G={f for f in F if set(f)<=H};T={u for u,v in F if v==24}
assert len(G)==111 and len(T)==7 and T==set(d['actual_triple_transversal'])
assert all(K(q)&G for q in I.combinations(sorted(H),4))
assert all(K(q)&G or set(q)&T for q in I.combinations(sorted(H),3))
assert any(not K(q)&F for q in I.combinations(range(25),3))
wcheck(25,F,d['word9'],9)
print('25/118, two actual labelled layers, independence exactly three and chromatic number exactly nine')
