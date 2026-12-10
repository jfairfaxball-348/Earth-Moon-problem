"""Independent replay of genuine guarded exterior four-sets and native growth."""
import json,itertools as I
from pathlib import Path
from functools import lru_cache
from rotation_replay import verify_pages,edge

def word(E,w,n):
 return len(w)==n and all(0<=c<9 for c in w)and all(w[a]!=w[b]for a,b in E)

def independent(E,S,k):
 return [q for q in I.combinations(sorted(S),k)if not any(g in E for g in I.combinations(q,2))]

def verify(d):
 E=verify_pages(d);n=d['n'];M=set(d['marked17']);U=set(range(n))-M
 assert len(M)==17 and not independent(E,M,3)and word(E,d['escape9'],n)
 r=tuple(d['reserve']);assert r in {tuple(x)for x in d['pages'][d['reserve_owner']]}
 w=d.get('rank9_before')
 if w is not None:assert word(E-{r},w,n)and w[r[0]]==w[r[1]]
 W=independent(E,U,4)
 assert [list(s)for s in W]==d['outer_quartets']
 # All marker singletons are legitimate possible singleton tags in the
 # seed matching. The guard property checks every mark regardless.
 for Q in W:assert all(any(edge(u,t)in E for t in Q)for u in M)
 if 'quartets' in d:
  assert W and set.intersection(*(set(s)for s in W))==set()
  assert {frozenset(q)for q in d['quartets']}=={frozenset(q)for q in W}
  assert min(sum(edge(u,t)in E for t in U)for u in M)>=2
 C=[set(q)for q in d['capacity_rooms']]
 assert len(C)==9 and sorted(len(t&M)for t in C)==[1]+[2]*8
 assert set.union(*(t&M for t in C))==M
 assert all(t<=set(range(n)) and not any(g in E for g in I.combinations(sorted(t),2))for t in C)
 assert all(len(t-M)==3 for t in C)
 A=[sum(1<<u for u in M-{v} if edge(u,v)not in E)if v in M else 0 for v in range(n)]
 @lru_cache(None)
 def p(m):
  if not m:return True
  a=m&-m;m^=a;q=m&A[a.bit_length()-1]
  while q:
   b=q&-q;q^=b
   if p(m^b):return True
  return False
 mask=sum(1<<u for u in M)
 assert all(p(mask^(1<<u))for u in M)
 core={q for q in E if set(q)<=M}
 print('native marker frontier',n,list(map(len,d['pages'])),'alpha-four sets',len(W),
       'common sites',sorted(set.intersection(*(set(s)for s in W)))if W else None,'room budget exactly 27')
 return core,M,r,d['reserve_owner']

if __name__=='__main__':
 D=json.loads(Path(__file__).with_name('certificate.json').read_text())
 for name,B in D.items():
  k=verify(B[0]);n=B[0]['n']
  for d in B[1:]:
   assert d['n']==n+1 and verify(d)==k;n+=1
