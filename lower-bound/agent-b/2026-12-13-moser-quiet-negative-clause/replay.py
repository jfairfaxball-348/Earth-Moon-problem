"""Independent literal layer and chromatic clause check."""
import json
from pathlib import Path
from itertools import combinations,product
from rotcheck import planar_rotation,e
P=Path(__file__).parent
d=json.loads((P/'chart.json').read_text());n=d['n'];Q=[set(map(tuple,q))for q in d['pages']]
E=set.union(*Q)
assert n==15 and len(E)==68 and not Q[0]&Q[1]
for q,r in zip(Q,d['rot']):planar_rotation(n,q,r)
L=list(map(tuple,d['flags']));u,v=L[0];a,b=L[1]
assert set(L[1])=={13,14} and u==d['split_hub'] and v==12
assert all(v not in edge for edge in Q[0])and all(u not in edge for edge in Q[1])
O=[set(map(tuple,q))for q in d['old_pages']]
P0=[{e(v if h and i==u else i,v if h and j==u else j)for i,j in q}for h,q in enumerate(O)]
for (i,j),h in d['new_spokes']:P0[h].add(e(i,j))
assert P0==Q
K=set(d['old_clique']);U=set(range(12))-K
assert len(K)==5 and len(U)==7
K0={e(x,y)for x,y in combinations(K,2)}|{e(x,y)for x in K for y in U}
B=set.union(*O)
assert K0<=B and len(B)==56
M=B-K0;assert len(M)==11 and all(set(edge)<=U for edge in M)
D0=sorted(U);G={u:i for i,u in enumerate(D0)}
A=[(G[x],G[y])for x,y in M]
def w(k):
 return next((w for w in product(range(k),repeat=7)if all(w[i]!=w[j]for i,j in A)),None)
assert w(3)is None and w(4)is not None
F=d['fold']
assert {e(x,y)for x,y in combinations(range(n),2)if F[x]==F[y]}==set(L)
Y={e(F[x],F[y])for x,y in E}
assert len(set(F))==13 and len(Y)==68 and Y==set(map(tuple,d['quotient_edges']))
C={F[u]for u in K}|{F[a]}
assert len(C)==6 and Y==({e(x,y)for x,y in combinations(C,2)}|{e(x,y)for x in C for y in set(F)-C}|{e(F[x],F[y])for x,y in M})
assert set(d['modes'])=={'00','01','10'}
for z,t in d['modes'].items():
 assert len(t)==n and all(0<=c<=8 for c in t)
 assert all(t[u]!=t[v]for u,v in E) and ''.join(str(int(t[u]==t[v]))for u,v in L)==z
print('15/68 native Moser negative clause; first pair truly opposite-isolated, both-match quotient K6 joined to a four-chromatic seven-site spindle.')
