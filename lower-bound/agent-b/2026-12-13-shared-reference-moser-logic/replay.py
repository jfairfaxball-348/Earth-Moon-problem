"""Standard-library replay of Moser logic gates and actual source ownership."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from rotcheck import planar_rotation,e
import base64,gzip,json
D=json.loads(gzip.decompress(base64.b64decode((Path(__file__).parent/'cert.b64').read_bytes())))
S={(0,1),(0,2),(1,2),(1,3),(2,3),(0,4),(0,5),(4,5),(4,6),(5,6),(3,6)}
H=set(combinations(range(6),2))|set(product(range(6),range(6,13)))|{e(6+u,6+v)for u,v in S}
assert not any(all(w[u]!=w[v]for u,v in S)for w in product(range(3),repeat=7))
def pages(d):
 Q=[set(map(tuple,p))for p in d['pages']]
 assert len(Q)==2 and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(d['n'],p,r)
 return Q
def topology(d,Q):
 E=set.union(*Q);L=list(map(tuple,d['flags']))
 assert E==H-set(L)
 return Q
B={t:topology(d,pages(d))for t,d in D['base'].items()}
def image(F,j):return {e(j.get(u,u),j.get(v,v))for u,v in F}
def verify_logic(n,Q,L,W):
 F=set.union(*Q)
 assert not F&set(L)
 for s in product((0,1),repeat=len(L)):
  b=''.join(map(str,s))
  if b in W:
   w=W[b];assert len(w)==n and all(0<=c<9 for c in w)
   assert all(w[u]!=w[v]for u,v in F)
   assert b==''.join(str(int(w[u]==w[v]))for u,v in L)
   continue
  # Add only the inequalities of this hypothesised colour state,
  # then identify its equalities in the COLOURING problem. This need
  # not preserve planarity and is not presented as a planar quotient.
  j={u:u for u in range(n)};A=F.copy()
  for (u,v),t in zip(L,s):
   if t:
    a,c=j[u],j[v];j={u:a if x==c else x for u,x in j.items()}
   else:A.add(e(u,v))
  if any(j[u]==j[v]for u,v in A):continue
  assert len({j[u]for u in range(13)})==13
  assert image(H,j)<=image(A,j)
C=Counter()
for d in D['positive']:
 Q=pages(d);o=d['operations'];slot={tuple(d['source_slot'])}if d['source_slot']else set()
 U={a:b for a,b in o['splits']};P=[p-slot for p in B[d['source']]];P[1]=image(P[1],U)
 for h,g in o['charges']:
  g=tuple(g);z=next(v for v in g if v in set(U)|set(U.values()))
  assert all(z not in f for f in P[h])
  P[h].add(g)
 assert P==Q
 L=list(map(tuple,d['flags']));W=d['words']
 assert set(W)=={''.join(map(str,x))for x in product((0,1),repeat=len(L))}-{d['forbidden']}
 verify_logic(d['n'],Q,L,W);C[d['type']]+=1
for d in D['dual']:
 Q=pages(d);a=d['anchor'];U=d['split_pages'];Z=d['charges']
 P=[image(q,{a:u})|{e(a,v)}for q,u,v in zip(B[d['underlying']],U,Z)]
 assert P==Q and all(sum(a in f for f in p)==1 for p in Q)
 L=list(map(tuple,d['flags']));W=d['modes'];assert set(W)=={'00','01','10'}
 verify_logic(d['n'],Q,L,W);C['same-reference NAND']+=1
for d in D['nor']:
 Q=pages(d);L=list(map(tuple,d['flags']))+[tuple(d['slot'])]
 W=d['words'];h=d['owner'];S0=[p.copy()for p in Q];S0[h].add(L[-1])
 assert S0==B[d['source']] and set(W)=={'001','010','100','110'}
 assert set.intersection(*map(set,L))=={d['anchor']}
 verify_logic(d['n'],Q,L,W);C['same-reference NOR']+=1
print('Native Moser gates and every exact ordinary-nine mode',dict(C))
