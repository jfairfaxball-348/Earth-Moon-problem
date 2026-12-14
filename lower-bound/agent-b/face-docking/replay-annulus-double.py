"""Cross-replay both opposed wheel receivers and their distinct strict cuts."""
from itertools import product
import json
from pathlib import Path
import sys
from replay import rotations, clique8

A,D=(json.loads(Path(f).read_text()) for f in sys.argv[1:])
E=set(map(tuple,D['edges']));F=set(map(tuple,A['edges']))
P=[set(map(tuple,p))for p in D['pages']];Q=[set(map(tuple,p))for p in A['pages']]
assert D['n']==38 and D['status']=='CONTROL' and len(E)==199 and list(map(len,P))==[99,100]
assert not P[0]&P[1] and E==P[0]|P[1]
z=(2,15)
assert P[0]==(Q[0]-{z})|{(v,37)for v in range(31,36)}
assert P[1]==Q[1]|{z}|{(v,37)for v in (2,3,8,15)}
assert F=={e for e in E if e[1]<37}
for p,r in zip(P,D['rot']):rotations(p,r,38)
assert not clique8(E,38)
w=D['word9'];assert len(w)==38 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
def count(w,omit):
    B={z for z in E if z[1]<31}
    assert len(w)==31 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in B)
    V=list(v for v in range(31,38)if v not in omit)
    L=[set(range(9))-{w[u]for u in range(31) if (u,v)in E}for v in V]
    T=[(V.index(u),V.index(v))for u,v in E if u in V and v in V]
    return sum(all(x[u]!=x[v]for u,v in T) for x in product(*L))
assert [[count(G['blocked'], S)for S in ({37},{36},set())]for G in (A,D)]==[[0,144,0],[192,0,0]]
print('38/199, pages 99+100, proper nine; the two opposed receivers each exclude a word the other admits')
