"""Standard-library replay of actual shared weighted receivers."""
from pathlib import Path
import json,itertools as I
from functools import lru_cache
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
def weighted(d):
 n=d['n'];F=draw(d);H=tuple(range(17));L=d['receiver'];weights={int(u):w for u,w in d['receiver_weights'].items()}
 assert len(L)==len(set(L)) and set(L)|set(H)==set(range(n)) and 1<=len(set(L)&set(H))<=2
 assert set(weights)==set(L) and all(isinstance(x,int) and x>0 for x in weights.values())
 assert all(K(q)&F for q in I.combinations(H,3))
 wcheck(n,F,d['word9'],9)
 # An ordinary-nine word partitions H into a singleton and eight old complement pairs.
 independent=[Z for i in range(len(L)+1)for Z in I.combinations(L,i)if not(K(Z)&F)]
 def cap(C):
  return max(sum(weights[u]for u in Z)for Z in independent
       if all((u not in H or u in C)and all(u==v or E(u,v)not in F for v in C)for u in Z))
 M={u:cap((u,))for u in H}
 C={(u,v):cap((u,v))for u,v in I.combinations(H,2)if(u,v)not in F}
 @lru_cache(None)
 def go(S):
  if not S:return 0
  a,*B=S
  return max((C[a,b]+go(tuple(v for v in B if v!=b))for b in B if(a,b)in C),default=-999)
 z=max(M[u]+go(tuple(v for v in H if v!=u))for u in H)
 assert z==d['capacity'] and d['threshold']==sum(weights.values())
 print(n,len(F),'native and exact-nine; genuine shared sites',sorted(set(L)&set(H)),
       '; total receiver weight and maximum matching capacity',sum(weights.values()),z)
for d in json.loads(Path(__file__).with_name('graphs.json').read_text()):
 weighted(d)
