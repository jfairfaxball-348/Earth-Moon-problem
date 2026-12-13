"""Independent standard-library colour covers and spherical page replays."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import json
from rotcheck import e,planar_rotation
def replay(d):
 n=d['n'];Q=[{tuple(f)for f in p}for p in d['pages']];E=set.union(*Q)
 a,b=d['inlet'];z,t=d['reserve'];U=d['old_labels'];H={tuple(q)for q in d['old_edges']}
 assert len(U)==19 and len(H)==79 and set(U)==set(range(n))-{a,b,z,t} and len(E)==len(d['edges'])
 assert not Q[0]&Q[1] and E=={tuple(e0)for e0 in d['edges']} and e(z,t)in E
 for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
 assert {e(u,v)for u,v in combinations(U,2)if e(u,v)in E}==H
 assert all(any(all(u not in f for f in q)for u in (a,b))for q in Q)
 assert all(sum(e(x,v)in E for x in (a,b))>=1 for v in U+[z,t])
 W=d['equal_before'];assert W[a]==W[b] and W[z]==W[t] and max(W)<9 and all(W[u]!=W[v]for u,v in E-{e(z,t)})
 m=len(U);all0=(1<<m)-1;A=[0]*m;J={u:i for i,u in enumerate(U)}
 for u,v in H:i,j=J[u],J[v];A[i]|=1<<j;A[j]|=1<<i
 sets={}
 def visit(s,nbr,avail):
  if s:sets[s]=nbr
  while avail:
   c=avail&-avail;avail-=c;i=c.bit_length()-1
   visit(s|c,nbr|A[i],avail&~A[i])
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
  u=max((u for u in range(m)if mask>>u&1),key=lambda i:(A[i]&mask).bit_count())
  if k==1:return mask in sets
  for s,nn in X[u]:
   if s&mask!=s or mask&~(s|nn):continue
   if p(mask^s,k-1):return True
  return False
 assert p(all0,8) and not p(all0,7)
 S=all0^sum(1<<J[v]for v in U if e(z,v)in E);T=all0^sum(1<<J[v]for v in U if e(t,v)in E)
 L=[s for s in sets if s&S==s];R=[s for s in sets if s&T==s]
 count=sum(not(s&t) and p(all0^(s|t),6)for s in L for t in R)
 assert count==d['compatible_distinct_pairs']
 q=d['quotient'];Z={int(u):v for u,v in q['merge'].items()};M=[{tuple(f)for f in p}for p in q['pages']];G=set.union(*M)
 assert q['n']==n-1 and len(set(Z.values()))==n-1 and Z[a]==Z[b]
 assert set(Z.values())==set(range(n-1)) and set(Z)==set(range(n))
 assert G=={e(Z[u],Z[v])for u,v in E} and not M[0]&M[1]
 for p0,r in zip(M,q['rot']):planar_rotation(n-1,p0,r)
 assert all(e(Z[a],v)in G for v in range(n-1)if v!=Z[a])
 w=q['word9'];assert len(w)==n-1 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in G)
 assert any(all(e(Z[u],Z[v])not in G for u,v in combinations(L,2))for L in combinations(U,3))
 print('Verified exact-nine actual quotient',n-1,len(G))
 print('Verified larger native Lunar control:',n,len(E),count,'exact equal-inlet ordered class pairs')
if __name__=='__main__':replay(json.loads(Path(__file__).with_name('chart.json').read_text()))
