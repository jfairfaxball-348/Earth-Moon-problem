"""Replay independently checkable colour certificates (not planar splits)."""
from itertools import combinations,product
from pathlib import Path
import json
def e(a,b):
 assert a!=b
 return (a,b) if a<b else (b,a)
def K(X):return {e(*x) for x in combinations(sorted(X),2)}
def J(A,B):return {e(a,b) for a,b in product(A,B)}
def verify(d):
 n=d['n']
 E=set(map(tuple,d['edges']));assert len(E)==len(d['edges']) and all(0<=a<b<n for a,b in E)
 source=d['base'];mp=[{int(k):v for k,v in M.items()}for M in d['maps']]
 A=source['arms'];ref=source['references'];y=source['flags'];G=source['guards'];t,=source['names'];k=len(A)
 assert len(A)==len(ref)==len(y)==len(mp);flags={a:i for i,a in enumerate(y)};reads={a:i for i,a in enumerate(ref)}
 assert len(flags)==len(reads)==k
 F={e(flags[a],flags[b])for a,b in source['ycomparisons']};P={e(reads[a],reads[b])for a,b in source['pcomparisons']}
 U=set()
 for i,B in enumerate(A):
  x0,y0,t0,p0=0,y[i],t,ref[i];m=mp[i]
  assert len(B)==len(set(B))==9-len(G) and {x0,y0,t0}<=set(B) and len({x0,y0,t0})==3
  assert len(set(B)|set(G)|{p0})==10 and set(m)==set(B)|set(G)|{p0} and len(set(m.values()))==10
  X=(K(B)-{e(x0,y0)})|K(G)|J(G,[*B,p0])|J([p0],set(B)-{t0})
  X={e(m[a],m[b])for a,b in X}
  U|=X
 F1=set();P1=set()
 for i,j in F:
  assert mp[i][0]==mp[j][0]
  F1.add(e(mp[i][y[i]],mp[j][y[j]]))
 for i,j in P:
  assert mp[i][t]==mp[j][t]
  P1.add(e(mp[i][ref[i]],mp[j][ref[j]]))
 assert F1==set(map(tuple,d['ycomparisons'])) and P1==set(map(tuple,d['pcomparisons']))
 assert E==U|F1|P1
 # In any nine-colouring, an arm is deficient iff x and y match.
 # A full arm exhausts the nonguard colours and p has exactly its
 # own name hue. Checked physical shared labels make the flag edges
 # forbid two deficient and the readout edges forbid two full.
 for D in product((False,True),repeat=k):
  assert any(D[i] and D[j] for i,j in F) or any(not D[i] and not D[j] for i,j in P)
 w=d['word10'];assert len(w)==n and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in E)
 print('exact ten; planar split not asserted:',n,len(E),'roles',len(F),len(P),'unfold',d['unfold'])
if __name__=='__main__':
 for d in json.loads(Path(__file__).with_name('graph.json').read_text()):
  verify(d)
