"""Compose the literal outer matching language with the four-port NAND."""
from pathlib import Path
from itertools import combinations
import json
from gatecheck import e,planar_rotation,quotient,coloured,verify,verify_fork
P=Path(__file__).resolve().parent
def partitions(n):
 if not n:yield ();return
 for p in partitions(n-1):
  for j in range(max(p,default=-1)+2):yield p+(j,)
def code(w):
 return ''.join(str(int(w[i]==w[j]))for i,j in combinations(range(len(w)),2))
def replay(d):
 n=d['n'];Q=[{tuple(f)for f in p}for p in d['pages']];E=set.union(*Q)
 assert n==24 and len(E)==109 and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
 I=tuple(d['inlet']);assert all(any(all(a not in f for f in p)for a in I)for p in Q)
 D=d['source'];K=d['NAND'];verify_fork(D);verify(K)
 J={int(u):v for u,v in d['map'].items()};x,y,p,t,q=d['marks']
 assert set(J.values())&set(range(D['n']))=={x,y,p}
 assert set(J.values())|set(range(D['n']))==set(range(n))
 H={tuple(f)for p0 in D['pages']for f in p0}
 G={tuple(f)for p0 in K['pages']for f in p0}
 assert E==H|{e(J[a],J[b])for a,b in G}
 assert {tuple(sorted(z))for z in D['gaps']}=={e(x,y),e(p,t)}
 P0=[*K['inlet'],K['third_mount'][0],next(u for u in K['outlet']if u!=K['third_mount'][0])]
 assert [J[u]for u in P0]==[x,y,p,q]
 patterns=set()
 for v in partitions(4):
  F=quotient(K['n'],G,[(e(P0[i],P0[j]),int(v[i]==v[j]))for i,j in combinations(range(4),2)])
  if F is not None and coloured(*F,9):patterns.add(code(v))
 result=set()
 for v in partitions(5):
  # The only permitted equalities among the outer four marks are the
  # two rainbow gaps, and at least one of them must hold.
  if any(v[i]==v[j]for i,j in combinations(range(4),2)if(i,j)not in {(0,1),(2,3)}):continue
  if v[0]!=v[1] and v[2]!=v[3]:continue
  if code([v[i]for i in (0,1,2,4)]) not in patterns:continue
  result.add(code(v))
 assert len(result)==6 and result==set(d['equal_inlet_languages'])
 for k,w in d['equal_inlet_languages'].items():
  assert len(w)==n and set(w)<=set(range(9))
  assert all(w[u]!=w[v]for u,v in E) and w[I[0]]==w[I[1]]
  assert code([w[x]for x in d['marks']])==k
 print('Verified 24/109 nested native palette: exactly six ordinary-nine modes at equal quiet inlet')
if __name__=='__main__':replay(json.loads((P/'chart.json').read_text()))
