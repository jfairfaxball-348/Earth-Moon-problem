"""Count the pure bridge cuts of two degree-eight stars on the three-piece rank-nine donor."""
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import json,sys,numpy as np

ALL=511
def count(S,B,compare_full=False):
 n=S['n'];assert n==31
 F={tuple(sorted(e))for e in S['edges']};E={e for e in F if e[1]<29}
 assert (29,30) in F
 A=({u for u,v in F if v==29},{u for u,v in F if v==30 and u<29})
 assert all(len(a)==8 for a in A)
 if compare_full:E|={tuple(e)for e in B['edges']}
 N=[set()for _ in range(29)]
 for u,v in E:N[u].add(v);N[v].add(u)
 blocks=[tuple(range(11)),tuple(range(11,19)),tuple(range(19,29))]
 pin={v:c for c,v in enumerate((0,1,4,5,6,7,8))}
 assert all(v in N[u]for u in pin for v in pin if u<v)
 def solve(U,bans,observe,initial=()):
  a=dict(zip(U,(ALL^b for b in bans)));W=dict(initial);R=set(U)-W.keys();out=Counter()
  for u,c in W.items():
   if not (a[u]>>c&1)or any(W.get(v)==c for v in N[u]):return out
   for v in R&N[u]:a[v]&=ALL^(1<<c)
  def walk(R,h,k):
   if not R:out[tuple(W[u]for u in observe),h,k]+=1;return
   u=min(R,key=lambda v:(a[v].bit_count(),-len(N[v]),v));S=R-{u};I=S&N[u];z=a[u]
   u0=u in A[0];u1=u in A[1]
   while z:
    b=z&-z;z^=b;W[u]=b.bit_length()-1;J=[v for v in I if a[v]&b]
    for v in J:a[v]^=b
    walk(S,h|b if u0 else h,k|b if u1 else k)
    for v in J:a[v]^=b
   W.pop(u,None)
  walk(R,*(sum(1<<c for c in {c for u,c in W.items()if u in A[t]})for t in (0,1)));return out
 L,M,R=blocks
 Lp=tuple(u for u in L if any(v in N[u]for v in M+R))
 Mp=tuple(u for u in M if any(v in N[u]for v in R))
 LM=tuple(tuple(Lp.index(u)for u in Lp if v in N[u])for v in M)
 LR=tuple(tuple(Lp.index(u)for u in Lp if v in N[u])for v in R)
 MR=tuple(tuple(Mp.index(u)for u in Mp if v in N[u])for v in R)
 def masks(w,O):return tuple(sum(1<<c for c in {w[i]for i in q})for q in O)
 @lru_cache(None)
 def middle(b):
  X=defaultdict(list)
  for (w,h,k),z in solve(M,b,Mp).items():X[masks(w,MR)].append((h,k,z))
  return [(w,np.asarray(v,dtype=np.int64).T)for w,v in X.items()]
 @lru_cache(None)
 def right(B):
  c=solve(R,B,());a=np.zeros((512,512),np.int64)
  for (_,h,k),z in c.items():a[h,k]+=z
  total=int(a.sum())
  for j in range(9):
   b=1<<j
   for i in range(0,512,2*b):
    a[i:i+b,:]+=a[i+b:i+2*b,:]
    a[:,i:i+b]+=a[:,i+b:i+2*b]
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
  return tuple(P[b]for b in B),np.array(P,dtype=np.int64)
 elig=cut=0
 for (w,h,k),a in solve(L,(0,)*len(L),Lp,pin.items()).items():
  x=masks(w,LR)
  for z,(b,c,mult) in middle(masks(w,LM)):
   bans,P=normalize(tuple(i|j for i,j in zip(x,z)))
   p,t=right(bans);elig+=a*int(mult.sum())*p
   if not p:continue
   u=h|b;v=k|c
   for j in range(9):
    T=ALL^(1<<j);mask=((u|v)&(1<<j))==0
    # Each degree-eight contact set cannot see all nine hues; demanding the other eight guarantees omission of j.
    if mask.any():cut+=a*int((mult*mask)@t[P[T&~u],P[T&~v]])
 assert not(elig%2 or cut%2)
 return elig//2,cut//2,(elig-cut)//2,right.cache_info().currsize

if __name__=='__main__':
 B=json.loads(Path(sys.argv[1]).read_text())
 for fn in sys.argv[2:]:
  S=json.loads(Path(fn).read_text())
  for full in (False,True) if any(e not in S['edges'] for e in B['edges']) else (False,):
   out=count(S,B,full)
   expected={(172,False):(31823029260,30561480,31792467780),
             (172,True):(24336879048,30561480,24306317568),
             (173,False):(24336879048,30561480,24306317568),
             (174,False):(19161243576,24923016,19136320560)}
   if Path(fn).name.startswith('linked-eights-'):assert out[:3]==expected[len(S['edges']),full]
   print(fn,'full comparison board' if full else 'actual board','eligible/cut/extendible/types:',*out,flush=True)
