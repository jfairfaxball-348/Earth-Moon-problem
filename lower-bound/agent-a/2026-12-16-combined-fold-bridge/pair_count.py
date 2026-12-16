from collections import Counter
from functools import lru_cache
from pathlib import Path
import json,sys

ALL=511
def count(S):
 n=S['n'];assert n in (29,30,31)
 E={tuple(sorted(e))for e in S['edges']};N=[set()for _ in range(31)]
 for u,v in E:N[u].add(v);N[v].add(u)
 blocks=[tuple(range(11)),tuple(range(11,19)),tuple(range(19,29))]
 pin={v:c for c,v in enumerate((0,1,4,5,6,7,8))}
 assert all(v in N[u]for u in pin for v in pin if u<v)
 def solve(U,bans,observe,initial=()):
  a=dict(zip(U,(ALL^b for b in bans)));W=dict(initial);R=set(U)-W.keys();out=Counter()
  for u,c in W.items():
   if not (a[u]>>c&1)or any(W.get(v)==c for v in N[u]):return out
   for v in R&N[u]:a[v]&=ALL^(1<<c)
  def walk(R,h,g):
   if not R:out[tuple(W[u]for u in observe),h,g]+=1;return
   u=min(R,key=lambda v:(a[v].bit_count(),-len(N[v]),v));S=R-{u};I=S&N[u];z=a[u]
   while z:
    b=z&-z;z^=b;W[u]=b.bit_length()-1;J=[v for v in I if a[v]&b]
    for v in J:a[v]^=b
    walk(S,h|b if 29 in N[u]else h,g|b if 30 in N[u]else g)
    for v in J:a[v]^=b
   W.pop(u,None)
  walk(R,sum(1<<c for c in {c for u,c in W.items()if 29 in N[u]}),sum(1<<c for c in {c for u,c in W.items()if 30 in N[u]}));return out
 L,M,R=blocks
 Lp=tuple(u for u in L if any(v in N[u]for v in M+R))
 Mp=tuple(u for u in M if any(v in N[u]for v in R))
 LM=tuple(tuple(Lp.index(u)for u in Lp if v in N[u])for v in M)
 LR=tuple(tuple(Lp.index(u)for u in Lp if v in N[u])for v in R)
 MR=tuple(tuple(Mp.index(u)for u in Mp if v in N[u])for v in R)
 def masks(w,O):return tuple(sum(1<<c for c in {w[i]for i in q})for q in O)
 @lru_cache(None)
 def middle(b):return solve(M,b,Mp)
 @lru_cache(None)
 def right(B):
  c=solve(R,B,());a=[(h,k,v)for (_,h,k),v in c.items()];return sum(v for _,_,v in a),a
 @lru_cache(None)
 def pair(B,L,Q):
  t,a=right(B);empty=bridge=0
  for h,g,w in a:
   x=L&~h;y=Q&~g
   if not x or not y:empty+=w
   elif x==y and x.bit_count()==1:bridge+=w
  return t,empty,bridge
 @lru_cache(None)
 def normalize(B):
  p={}
  for b in B:
   while b:
    t=b&-b;b^=t
    if t not in p:p[t]=1<<len(p)
  for i in range(9):
   t=1<<i
   if t not in p:p[t]=1<<len(p)
  P=[0]*512
  for z in range(1,512):
   b=z&-z;P[z]=P[z^b]|p[b]
  return tuple(P[b]for b in B),P
 elig=cut=bridge=0
 for (w,h,f),a in solve(L,(0,)*len(L),Lp,pin.items()).items():
  x=masks(w,LR)
  for (z,k,g),b in middle(masks(w,LM)).items():
   bans,P=normalize(tuple(i|j for i,j in zip(x,masks(z,MR))))
   t,e,j=pair(bans,P[ALL^(h|k)],P[ALL^(f|g)])
   elig+=a*b*t;cut+=a*b*e;bridge+=a*b*j
 assert not(elig%2 or cut%2 or bridge%2)
 return elig//2,cut//2,bridge//2,(elig-cut-bridge)//2,right.cache_info().currsize

if __name__=='__main__':
 for p in sys.argv[1:]:
  D=json.loads(Path(p).read_text())
  obs=count(D)
  print(p,obs,flush=True)
  assert obs[:4]==(29302307496,0,24419088,29277888408)
  D['edges'].append([1,13])
  obs=count(D)
  print('restored comparison (colour logic only)',obs,flush=True)
  assert obs[:4]==(24336879048,0,24419088,24312459960)
