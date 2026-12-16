"""Exact three-piece native donor projection, for arbitrary added old comparisons.

Specify a labelled graph on the fixed 29 donor sites, optionally with one exterior receiver.
Colour names on the donor's 7-clique are pinned to 0..6. Divide word counts by
two at the end since both remaining colours are used in every donor colouring.
"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json,sys

ALL=511
def count(S):
 n=S['n'];assert n in (29,30)
 E={tuple(sorted(e))for e in S['edges']};N=[set()for _ in range(30)]
 for u,v in E:N[u].add(v);N[v].add(u)
 blocks=[tuple(range(11)),tuple(range(11,19)),tuple(range(19,29))]
 pin={v:c for c,v in enumerate((0,1,4,5,6,7,8))}
 assert all(v in N[u]for u in pin for v in pin if u<v)
 def solve(U,bans,observe,initial=()):
  a=dict(zip(U,(ALL^b for b in bans)));W=dict(initial);R=set(U)-W.keys();out=Counter()
  for u,c in W.items():
   if not (a[u]>>c&1)or any(W.get(v)==c for v in N[u]):return out
   for v in R&N[u]:a[v]&=ALL^(1<<c)
  def walk(R,h):
   if not R:out[tuple(W[u]for u in observe),h]+=1;return
   u=min(R,key=lambda v:(a[v].bit_count(),-len(N[v]),v));S=R-{u};I=S&N[u];z=a[u]
   while z:
    b=z&-z;z^=b;W[u]=b.bit_length()-1;J=[v for v in I if a[v]&b]
    for v in J:a[v]^=b
    walk(S,h|b if 29 in N[u]else h)
    for v in J:a[v]^=b
   W.pop(u,None)
  walk(R,sum(1<<c for c in {c for u,c in W.items()if 29 in N[u]}));return out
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
  c=solve(R,B,());a=[c[(),h]for h in range(512)];total=sum(a)
  for j in range(9):
   b=1<<j
   for z in range(512):
    if not z&b:a[z]+=a[z|b]
  return total,a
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
 elig=cut=0
 for (w,h),a in solve(L,(0,)*len(L),Lp,pin.items()).items():
  x=masks(w,LR)
  for (z,k),b in middle(masks(w,LM)).items():
   bans,P=normalize(tuple(i|j for i,j in zip(x,masks(z,MR))))
   p,t=right(bans);elig+=a*b*p;cut+=a*b*t[P[ALL^(h|k)]]
 assert not(elig%2 or cut%2)
 return elig//2,cut//2,(elig-cut)//2,right.cache_info().currsize

if __name__=='__main__':
 for fn in sys.argv[1:]:
  out=count(json.loads(Path(fn).read_text()))
  expected={'wide-fold-30-160.json':(95185842480,20772877500,74412964980),'wide-fold-30-152.json':(222639840000,44967312000,177672528000),'rephased-fold-161.json':(95185842480,41719761000,53466081480),'rephased-fold-164.json':(57241962432,25040997720,32200964712),'combined-fold-156.json':(24336879048,0,24336879048),'combined-remount-165.json':(24336879048,508326336,23828552712)}.get(Path(fn).name)
  if expected:assert out[:3]==expected,(out,expected)
  print(fn,'old/blocked/extendible/right types:',*out,flush=True)
