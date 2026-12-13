from itertools import combinations,product
from pathlib import Path
import json
from rotcheck import e,planar_rotation
P=Path(__file__).resolve().parent
def K(S):return set(combinations(sorted(S),2))
def check(d):
 n=d['n'];Q=[set(map(tuple,p))for p in d['pages']];E=set(map(tuple,d['edges']))
 assert E==set.union(*Q)and not Q[0]&Q[1]
 for p,r in zip(Q,d['rot']):planar_rotation(n,p,r)
 w=d['word9'];assert len(w)==n and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in E)
 return E
if __name__=='__main__':
 d=json.loads((P/'graph.json').read_text());old=d['source'];F=check(old);E=check(d)
 h=tuple(d['held']);t=set(map(tuple,d['traded']))
 assert d['n']==old['n']==15 and len(F)==69 and len(E)==68 and t==F-E and E-F=={h}
 assert h==(5,6) and t=={(6,11),(6,12)}
 A,B=map(set,d['banks']);s=d['spare'];G={4,13};V=A|B|{s}
 assert len(A)==len(B)==6 and V|G==set(range(15))
 assert K(A)|K(B)<=E and K(range(15))-K(V)<=E
 A0={u for u in A if e(u,s)not in E};B0={u for u in B if e(u,s)not in E}
 assert A0=={14}and B0=={11,12}
 assert E&{e(a,b)for a,b in product(A,B)}=={e(a,b)for a,b in product(A0,B0)}
 assert all(K(T)&E for T in combinations(sorted(V),3))
 # Thus 13 old sites need at least seven colours; the two real
 # universal guards need two private colours.  The given word is optimal.
 print('15/68 exact-nine native donor; one physical spare spoke replaces two bank contacts.')
