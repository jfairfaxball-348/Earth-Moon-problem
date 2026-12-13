"""Checks split and charged reciprocal gates without any graph or SAT library."""
from itertools import combinations,product
from pathlib import Path
import json
from rotcheck import planar_rotation,e
D=json.loads((Path(__file__).parent/'cert.json').read_text())
def comb(U):
 return {e(a,b)for a,b in combinations(U,2)}
def read(d):
 n=d['n'];P=[set(map(tuple,q))for q in d['pages']]
 assert len(P)==len(d['rot'])==2 and not P[0]&P[1]
 for E,r in zip(P,d['rot']):planar_rotation(n,E,r)
 return P,set.union(*P)
def witnesses(d,flags,E,modes):
 n=d['n'];W=d['modes'];assert set(W)==set(modes)
 for mode,w in W.items():
  assert len(w)==n and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in E)
  assert ''.join(str(int(w[u]==w[v]))for u,v in flags)==mode
def split(P,a,b):
 # Copy a to b only in page one. Both terminal sites are isolated
 # in their inactive page until an explicit charge is added.
 return [P[0].copy(),{e(b if u==a else u,b if v==a else v)for u,v in P[1]}]
def quiet(P,a,b):
 assert all(b not in z for z in P[0]) and all(a not in z for z in P[1])
parents={}
for d in D['parents']:
 n=d['n'];P,E=read(d);S=d['shared'];B,C=d['arms'];t=len(S)
 assert (n,len(E),t)in ((13,66,5),(14,72,4))
 assert sorted(S+B+C+[0,1,2,3])==list(range(n))
 assert {e(u,v)for u in S for v in range(n)if u!=v}<=E
 assert comb(B)|comb(C)|{e(i,j)for i in B for j in (2,3)}|{e(i,j)for i in C for j in (0,1)}|{(0,2),(1,3)}<=E
 assert all(sum(e(u,j)in E for j in (0,1))==1 for u in B)
 assert all(sum(e(u,j)in E for j in (2,3))==1 for u in C)
 assert len(B)==len(C)==7-t and not ({(0,1),(2,3)}&E)
 # If exactly one flag is true the arm whose all-neighbour flag is
 # false sees two distinct hues there and a third at its partial
 # neighbour flag: the matched flag touches each false flag site
 # by (0,2) and (1,3). Including the universal clique needs ten.
 witnesses(d,[(0,1),(2,3)],E,('00','11'))
 parents[n]=P
counts={}
for d in D['gates']:
 P,E=read(d);n=d['n'];L=list(map(tuple,d['flags']));assert not(set(L)&E)
 if d.get('mode')=='conditional-iff':
  kind=d['mode'];m=n-1;w=d['extra']['reserve'];assert [*L]==[(w,m),(0,1),(2,3)]
  Q=split(parents[m],w,m);assert P==Q;quiet(P,w,m)
  # Matching the opposite isolates restores exactly the parent's
  # restrictions. Hence the original flags agree in that branch.
  modes=('000','001','010','011','100','111')
 elif d.get('mode')=='quiet-double-veto':
  kind=d['mode'];m=n-2;w=d['extra']['reserve'];a=d['extra']['split'];b=a^1
  assert L==[(w,m),(a,m+1),(2,3)if a<2 else (0,1)]
  Q=split(split(parents[m],w,m),a,m+1)
  x=tuple(d['extra']['charged']);h=d['extra']['charged_page']
  assert h in (0,1) and x==e(a if h else m+1,b)
  assert x not in set.union(*Q)
  assert all((a if h else m+1)not in z for z in Q[h])
  Q[h].add(x);assert P==Q;quiet(P,w,m)
  # If both aliases match, contracting them restores the parent
  # with an actual edge ab. The old ab flag is therefore false,
  # contradicting the matched output by the parent's equivalence.
  modes=('000','001','010','011','100','101','110')
 else:
  kind='charged-NAND2';m=n-1;a=d['old_split'];b=a^1
  assert L==[(a,m),(2,3)if a<2 else(0,1)]
  Q=split(parents[m],a,m);h=d['charged_page'];x=tuple(d['charged'])
  assert h in (0,1) and x==e(a if h else m,b) and x not in set.union(*Q)
  assert all((a if h else m)not in z for z in Q[h])
  Q[h].add(x);assert P==Q
  modes=('00','01','10')
 witnesses(d,L,E,modes)
 counts[kind]=counts.get(kind,0)+1
assert counts=={'conditional-iff':1,'quiet-double-veto':8,'charged-NAND2':16}
print('Verified reciprocal parents and native conditional gates:',counts)
