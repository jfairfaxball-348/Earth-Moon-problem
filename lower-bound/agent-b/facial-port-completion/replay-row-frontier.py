"""Replay the endpoints, page geometry and all remaining palette alignments."""
import runpy,json
from itertools import permutations,product
from pathlib import Path
P=Path(__file__).resolve().parent
Y=runpy.run_path(str(P/'replay-native-ports.py'));read=Y['read'];check=Y['check']
A,B=read('four-aperture-0'),read('four-aperture-1')
G=read('four-port-glue-54');E,_=check(G);E=set.union(*E);U=G['ports'];M=G['second_map'];V={v:u for u,v in enumerate(M)}
D=json.loads((P.parent/'2026-12-15-sparse-dual-receivers'/'sparse134-donor.json').read_text())
F=set(map(tuple,D['edges']));T=F|{tuple(sorted((M[u],M[v])))for u,v in F}
X=read('row-frontier');Q,_=check(X);S=set.union(*Q)
add=set(map(tuple,X['added']));omit=set(map(tuple,X['omitted']))
assert omit<=E-T and add.isdisjoint(E) and S==(E-omit)|add
assert all(u<29 and u not in U and v>=29 for u,v in add)
a,b=X['left_word'],X['right_word']
assert all(a[u]!=a[v]for u,v in A['edges'])and all(b[u]!=b[v]for u,v in B['edges'])
assert set(a)==set(b)==set(range(9)) and [a[u]for u in U]==[b[u]for u in U]==[0,1,2,3]
j={e:(a[e[0]],b[V[e[1]]])for e in add}
r=tuple(X['row_hues']);c=tuple(X['column_hues'])
expected=set(product(r,c))
assert len(r)==2 and len(c)==4 and min(r+c)>=4 and set(j.values())<=expected
assert len(j)==len(set(j.values()))
C={i:{v if u==i else u for u,v in S if i in (u,v)}for i in range(X['n'])}
def clique(A,k):
 while len(A)>=k:
  i=A.pop()
  if k==1 or clique(A&C[i],k-1):return True
 return False
assert not clique(set(C),8)
def surviving(L):
 return [p for p in permutations(range(4,9))if all(a[u]!=p[b[V[v]]-4]for u,v in L)]
P0=surviving(add)
if len(add)==7:
 assert len(P0)==6
 w=a+[None]*25
 for v,u in V.items():w[v]=b[u] if b[u]<4 else P0[0][b[u]-4]
 assert all(w[u]!=w[v]for u,v in S)
else:
 assert len(add)==8 and not P0
 assert all(len(surviving(add-{e}))==6 for e in add)

 W={tuple(e):w for e,w in X['ablations']};assert W.keys()==add
 for (u,v),w in W.items():
  assert len(w)==X['n'] and all(0<=z<9 for z in w)
  assert w[u]==w[v] and all(w[x]!=w[y]for x,y in S-{(u,v)})
 open_chart=read('row-open');O,_=check(open_chart);old=set.union(*O)
 z=tuple(X['closing_edge'])
 assert z in add and old==S-{z}
 assert len((O[0]^Q[0])&old)==8
print('Native chart' ,X['n'],len(S),list(map(len,Q)),'distinct rectangle cells',len(add),'remaining alignments',len(P0))
print('Missing cells:',sorted(expected-set(j.values())))
