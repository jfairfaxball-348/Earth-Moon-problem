"""Complete independent class-cover replay for a native held Lunar triangle."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import json
from rotcheck import e,planar_rotation
def coverage(U,H):
 m=len(U);all0=(1<<m)-1;A=[0]*m;J={u:i for i,u in enumerate(U)}
 for u,v in H:i,j=J[u],J[v];A[i]|=1<<j;A[j]|=1<<i
 sets={}
 def visit(s,nbr,avail):
  if s:sets[s]=nbr
  while avail:
   c=avail&-avail;avail-=c;i=c.bit_length()-1;visit(s|c,nbr|A[i],avail&~A[i])
 visit(0,0,all0)
 X=[[]for _ in U]
 for s,M in sets.items():
  for i in range(m):
   if s>>i&1:X[i].append((s,M))
 for tab in X:tab.sort(key=lambda t:-t[0].bit_count())
 @lru_cache(None)
 def p(mask,k):
  if not mask:return True
  if k<=0:return False
  if mask.bit_count()<=k:return True
  if k==1:return mask in sets
  u=max((u for u in range(m)if mask>>u&1),key=lambda i:(A[i]&mask).bit_count())
  return any(p(mask^s,k-1)for s,nn in X[u]if s&mask==s and not(mask&~(s|nn)))
 assert p(all0,8)and not p(all0,7)
 def count(lists):
  masks=[sum(1<<J[u]for u in v)for v in lists]
  def iterate(i,left):
   if i==len(masks):return int(p(left,8-i))
   v=masks[i]&left
   return sum(iterate(i+1,left^r)for r in sets if r&v==r)
  return iterate(0,all0)
 return count
def verify(d):
 n=d['n'];I=d['inlet'];T=d['triangle'];r=tuple(d['reserve']);Q=[{tuple(f)for f in p}for p in d['pages']];E=set.union(*Q)
 assert E==set(map(tuple,d['edges']))and not Q[0]&Q[1]and set(combinations(T,2))<=E and r in E
 for q,s in zip(Q,d['rot']):planar_rotation(n,q,s)
 assert all(any(all(u not in f for f in q)for u in I)for q in Q)
 U=sorted(set(range(n))-set(I)-set(T));H={f for f in E if set(f)<=set(U)}
 assert len(U)==19 and len(H)==79 and H==set(map(tuple,d['body']))
 assert all(any(e(u,v)in E for v in I)for u in U+T)
 W=d['word_equal_before'];assert W[I[0]]==W[I[1]]and W[r[0]]==W[r[1]]and all(W[u]!=W[v]for u,v in E-{r})
 Z=d['after'];assert len(Z)==n and set(Z)<=set(range(9))and Z[I[0]]==Z[I[1]]and all(Z[u]!=Z[v]for u,v in E)
 F=coverage(U,H);L=[[u for u in U if e(t,u)not in E]for t in T]
 q=F(L);assert q>0
 if 'exact_distinct_class_triples'in d:assert q==d['exact_distinct_class_triples']
 d0=d['quotient'];M={int(u):v for u,v in d0['map'].items()};J=[{tuple(e0)for e0 in q0}for q0 in d0['pages']];F0=set.union(*J)
 assert not J[0]&J[1] and len(set(M.values()))==n-1 and M[I[0]]==M[I[1]]
 assert F0=={e(M[u],M[v])for u,v in E}
 for g,s0 in zip(J,d0['rot']):planar_rotation(n-1,g,s0)
 w=d0['word9'];assert set(w)==set(range(9))and all(w[u]!=w[v]for u,v in F0)
 assert all(e(M[I[0]],v)in F0 for v in range(n-1)if v!=M[I[0]])
 print('Verified 3-selector Lunar control',n,len(E),'; exact-nine quotient',n-1,len(F0),';',q,'compatible ordered old class triples')
 return q
if __name__=='__main__':
 for d in json.loads(Path(__file__).with_name('charts.json').read_text()):verify(d)
