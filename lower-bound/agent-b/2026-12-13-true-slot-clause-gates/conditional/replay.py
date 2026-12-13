"""Check a native conditional positive plate and the concrete four-mark return obstruction."""
import json
from itertools import combinations
from pathlib import Path
from rotcheck import planar_rotation,e
P=Path(__file__).parent
D=json.loads((P/'examples.json').read_text())
def K(s):return {e(u,v)for u,v in combinations(s,2)}
def pages(d):
 n=d['n'];A=[set(map(tuple,p))for p in d['pages']]
 assert len(A)==2 and not A[0]&A[1]
 for q,r in zip(A,d['rot']):planar_rotation(n,q,r)
 return A,set.union(*A)
def flags(w,L):return ''.join(str(int(w[u]==w[v]))for u,v in L)
if __name__=='__main__':
 c=D['conditional'];Q,E=pages(c)
 assert c['n']==11 and len(E)==43
 a,b=c['flags'][0];G=list(map(tuple,c['flags'][1:]))
 assert len(set([a,b,*G[0],*G[1]]))==6
 assert all(b not in e for e in Q[0]) and all(a not in e for e in Q[1])
 H={u:(a if u==b else u)for u in range(11)}
 W={e(H[u],H[v])for u,v in E}
 assert W==K(range(10))-set(G)
 assert set(c['modes'])=={'000','001','010','011','101','110','111'}
 for z,w in c['modes'].items():
  assert len(w)==11 and set(w)<=set(range(9))and flags(w,c['flags'])==z
  assert all(w[u]!=w[v]for u,v in E)
 # If aliases match, H is also colourable. Its only missing edges
 # are the two named output gaps, so all three flags cannot be 100.
 print('11/43 exact conditional positive clause, with opposite-sheet isolates.')
 for f in G:
  t=next(g for g in G if g!=f)
  K9=K(v for v in range(10)if v!=t[0])
  assert len(K9)==36 and K9<=W|{f}
 n=D['thin'];A,F=pages(n);L=list(map(tuple,n['flags']))
 assert n['n']==15 and len(F)==69 and len(set(sum(L,())))==4
 for i,(a,b) in enumerate(L):
  q=set(L[1-i])
  J={u:(a if u==b else u)for u in range(n['n'])if u not in q}
  X={e(J[u],J[v])for u,v in F if u in J and v in J}
  C=D['negative_reduced_cliques'][i]
  assert len(C)==len(set(C))==9 and K(C)<=X
 # For each f, F minus the other flag cannot disconnect its ends
 # on both sheets: identifying across two pairs of components would
 # give the checked K9. A same-sheet exterior path restores f inside
 # the bare positive plate, contradicting its checked K9 after f.
 print('Bare positive plate cannot share just the two flag pairs with the compact 15/69 lift.')
