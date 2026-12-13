"""Labelled support and exact ordinary-ten proof for the new shared-old portfolio."""
from itertools import combinations,product
from pathlib import Path
import json
P=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(combinations(sorted(V),2))
def base(j):
 if j==0:
  old=set(range(10));q,r=6,7;a,b=10,11
  C=range(5,10);R=range(5)
  U=K(C)|{(i,k)for i in R for k in C}|{(0,1),(1,2),(2,3),(3,4),(0,4)}
 else:
  old=set(range(1,9));q,r=2,3;a,b=9,10;U=K(old)
 return U|{(a,b)}|{e(x,h)for x,h in product(old-{q,r},(a,b))}
def row(d):
 M=list(map(dict,d['maps']));A=d['anchors'];n=d['n'];q,r=d['slots'];x=d['shared_old'];T={q,r,x};F=set();seen=set()
 assert n==26 and len(set(A))==6 and T.isdisjoint(A)
 for i,m in enumerate(M):
  assert set(m)==(set(range(12))if not i else set(range(1,11))) and len(set(m.values()))==len(m)
  assert (m[6],m[7])==(q,r)if not i else (m[2],m[3])==(q,r)
  assert [m[10],m[11]]==A[:2]if not i else [m[9],m[10]]==A[2*i:2*i+2]
  U=set(m.values());assert U&seen==(T if i else set());seen|=U
  F|={e(m[u],m[v])for u,v in base(i)}
 assert seen==set(range(n))and len(F)==133
 a,b,u,v,y,z=A;C={e(q,a),e(q,b),e(r,u),e(r,y),e(q,z)}|{e(p,t)for p,t in product((a,b),(v,z))}|{e(u,y)}
 C.add(e(v,y)if d['mode'].startswith('one')else e(q,v))
 assert len(C)==11 and C.isdisjoint(F)
 assert {tuple(f)for f in d['added']}==C
 G=F|C;assert G=={tuple(f)for f in d['edges']}and len(G)==144
 # No nine-word: soft apices must include r, so neither literal r-
 # carrier may use r. Both literal pairs must take q on eligible
 # carriers, and the required comparisons separate all of those.
 assert e(v,a)in G and e(z,a)in G and e(v,b)in G and e(z,b)in G
 assert e(u,y)in G and (e(v,y)in G or e(q,v)in G)
 Soft=set(M[0].values())
 assert {f for f in G if bool(set(f)&(Soft-T)) and bool(set(f)-Soft)}=={e(p,u0)for p,u0 in product((a,b),(v,z))}
 assert e(v,z)not in G and e(q,z)in G
 for p,p0 in ((a,b),(b,a)):
  for y0 in (v,z):
   D={u0 for u0 in range(n)if e(p,u0)in G and e(y0,u0)in G}
   assert D<={p0,x,q}
 w=d['word10'];assert len(w)==n and set(w)==set(range(10))and all(w[u]!=w[v]for u,v in G)
 print('Exact ten on a triple true old seam',n,len(G),d['soft_shared_role'],d['mode'])
if __name__=='__main__':
 for d in json.loads((P/'targets.json').read_text()):row(d)
