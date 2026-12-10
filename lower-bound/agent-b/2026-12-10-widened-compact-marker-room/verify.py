"""Pure replay of the widened compact marker room budget."""
import itertools as I,json
from functools import lru_cache
from pathlib import Path
from rotation_replay import verify_pages,edge
def ck(d):
 n=d['n'];E=verify_pages(d);M=set(d['marked17']);X=set(d['authority']);Y=set(d['rebate_clique']);U=set(range(n))-M
 assert len(M)==13 and len(X)==11 and M==X|Y and not X&Y and len(Y)==2
 assert all(any(p in E for p in I.combinations(s,2))for s in I.combinations(sorted(M),3))
 A=sorted(v for v in X if all(edge(u,v)in E for u in X-{v}));B=X-set(A)
 assert len(A)==6 and len(B)==5 and all(sum(edge(v,u)in E for u in B-{v})==2 for v in B)
 r=tuple(d['reserve']);assert r in set(map(tuple,d['pages'][d['reserve_owner']]))
 def ok(w,F):
  assert len(w)==n and all(0<=u<9 for u in w)and all(w[a]!=w[b]for a,b in F)
 w=d['rank9_before'];assert w is not None and w[r[0]]==w[r[1]]
 ok(w,E-{r});ok(d['escape9'],E)
 V=[(v,)for v in sorted(M)]+[p for p in I.combinations(sorted(M),2)if p not in E];Q={}
 for p in V:
  Z=U-{u for u in U if any(edge(u,v)in E for v in p)}
  Q[p]=max(i for i in range(len(Z)+1)if any(not any(g in E for g in I.combinations(s,2))for s in I.combinations(sorted(Z),i)))
 @lru_cache(None)
 def configurations(U,k):
  if not U:return ((),)if k==0 else ()
  a,*rest=U;R=tuple(rest);Z=[]
  if len(U)>2*k:Z.extend(((a,),*P)for P in configurations(R,k))
  if k:
   for b in R:
    if (a,b)in Q:Z.extend(((a,b),*P)for P in configurations(tuple(v for v in R if v!=b),k-1))
  return tuple(Z)
 possible=configurations(tuple(sorted(M)),4);assert possible
 T={t for p in possible for t in p}
 cap=max(sum(Q[t]for t in p)for p in possible)
 assert cap==d['max_exterior_capacity'] and cap<=8
 assert max(Q[t]for t in T)==1 and any(set(t)&Y and Q[t]==1 for t in T)
 print('widened native marker',n,list(map(len,d['pages'])),'exact capacity',cap,'outside',len(U))
if __name__=='__main__':
 for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):ck(d)
