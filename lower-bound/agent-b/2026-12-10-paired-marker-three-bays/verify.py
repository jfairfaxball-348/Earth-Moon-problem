"""Replay actual native bay growth and the exact marker room relaxation."""
import itertools as I,json
from pathlib import Path
from functools import lru_cache
from rotation_replay import verify_pages,edge

def choose_ind(E,L,k):
 return (s for s in I.combinations(sorted(L),k)if not any(p in E for p in I.combinations(s,2)))

def word(E,w,n):
 return len(w)==n and all(0<=u<9 for u in w)and all(w[a]!=w[b]for a,b in E)

def check(d):
 n=d['n'];E=verify_pages(d);M=set(d['marks']);V=set(range(n));U=V-M
 assert M==set(range(17)) and next(choose_ind(E,M,3),None)is None
 assert word(E,d['word9'],n)
 conditions=[(x, )for x in sorted(M)]+list(choose_ind(E,M,2))
 b= {t:sum(1<<v for v in t)for t in conditions};A={}
 for t in conditions:
  Q=U-{v for u in t for v in U if edge(u,v)in E}
  A[t]=next(k for k in range(4,-1,-1)if next(choose_ind(E,Q,k),None)is not None)
  assert A[t]<=3
 C={b[t]:A[t]for t in b if len(t)==2}
 @lru_cache(None)
 def match(m):
  if not m:return 0
  a=m&-m;s=m^a;best=-200
  while s:
   c=s&-s;s^=c
   z=C.get(a|c)
   if z is not None:best=max(best,z+match(m^a^c))
  return best
 mark=sum(1<<u for u in M)
 cap=max(A[u,]+match(mark^(1<<u))for u in M);assert cap==d['cap']
 r=tuple(d['reserve']);assert r in {tuple(p)for p in d['pages'][d['reserve_owner']]}
 assert word(E-{r},d['before'],n)and d['before'][r[0]]==d['before'][r[1]]
 A=set();Z=set()
 for m,(u,v),h in d['groups']:
  assert not A&set(m);A|=set(m);assert not Z&{u,v};Z|={u,v};assert (u,v)in E
  assert all((edge(u,x)in E)==(x in m)==(edge(v,x)in E)for x in M)
 assert A==M and len(Z)==8
 assert set(I.combinations(d['tri'],2))<=E
 assert len(list(choose_ind(E,Z,4)))==8
 if 'bays'in d:
  H=set()
  for Q,W in zip(d['bays'],d['bay_contacts'],strict=True):
   assert len(Q)==len(set(Q)) and not H&set(Q);H|=set(Q)
   assert set(I.combinations(Q,2))<=E and all({u for u in Z if edge(u,v)in E}==set(W) for v in Q)
  assert H==U-Z
 if 'preports' in d:
  for u,C in d['preports'].items():assert {v for v in Z if edge(int(u),v)in E}==set(C)
 for S in choose_ind(E,U,4):
  assert set(S)<=Z and all(set(S)&set(bb)for _,bb,_ in d['groups'])
 print('native paired bay',n,list(map(len,d['pages'])),'exact room bound',cap,'spare exterior',n-17)
 return E,M

if __name__=='__main__':
 D=json.loads(Path(__file__).with_name('certificate.json').read_text())
 for k,L in D.items():
  for q in L:check(q)
