"""Check every tip-equality phase with explicit nine-words; geometry routine credited to Agent A."""
from pathlib import Path
import sys,gzip,base64,json,itertools as I
def E(u,v):return (min(u,v),max(u,v))
def K(W):return set(I.combinations(sorted(set(W)),2))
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
def partitions(k,word=()):
 if len(word)==k:yield word
 else:
  for c in range(max(word,default=-1)+2):yield from partitions(k,word+(c,))
for d in json.loads(gzip.decompress(base64.b85decode(b''.join(Path(__file__).with_name('data.b85').read_bytes().split())))):
 F=draw(d);n=d['n'];groups=d['roots'];R=sum(groups,[]);J={v:i for i,v in enumerate(R)};h=tuple(d['held']);assert {g for g in F if set(g)<=set(R)}=={h}
 H={g for g in F if g[1]<24};assert all(K(q)&H for q in I.combinations(range(24),4))
 for group in groups:
  S=[v for v in range(24)if all(E(v,u)not in F for u in group)];assert K(S)<=H
 W=d['before'];wcheck(n,F-{h},W,9);assert {W[u]for u in R}.isdisjoint(W[:24])and len({W[u]for u in R})==1
 allowed=set()
 for w in partitions(len(R)):
  if w[J[h[0]]]==w[J[h[1]]]:continue
  if all(len({w[J[v]]for v in G})==1 for G in groups):continue
  allowed.add(w)
 seen=set()
 for w,word in d['profiles']:
  w=tuple(w);assert w in allowed and w not in seen
  wcheck(n,F,word,9);assert w==tuple(word[v]for v in R);seen.add(w)
 assert seen==allowed and len(seen)==({5:36,6:150}[len(R)])
 print(n,len(F),'edges;',len(seen),'complete ordinary-nine root profiles, with real held edge',h)
