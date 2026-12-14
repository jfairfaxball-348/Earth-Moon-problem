"""Replay a true two-hue cross-petal equality followed by its drawn comparison."""
from itertools import product
from pathlib import Path
import json
import sys
from replay import rotations, clique8

PTH=Path(__file__).resolve().parent
base=json.loads((PTH/"native-petal-ladder.json").read_text())
d=json.loads(Path(sys.argv[1]).read_text())
n=d['n'];m=base['board_n']
assert n==base['n']==38 and m==31 and d['status']=='CONTROL'
A=set(map(tuple,base['edges']));E=set(map(tuple,d['edges']))
assert len(E)==len(d['edges'])==214 and all(0<=u<v<n for u,v in E)
p,q=34,36
assert E==A|{(p,q)} and (p,q)not in A
P=[set(map(tuple,s))for s in d['pages']]
assert len(P)==len(d['rot'])==2 and P[0]|P[1]==E and not P[0]&P[1] and (p,q)in P[0]
for a,r in zip(P,d['rot']):rotations(a,r,n)
assert not clique8(E,n)
w=d['word9']; assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)

def extend(F,w):
    assert len(w)==m and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F if v<m)
    L=[set(range(9))-{w[u]for u in range(m)if (u,v)in F}for v in range(m,n)]
    T=[(u-m,v-m)for u,v in F if u>=m]
    return [s for s in product(*L)if all(s[u]!=s[v]for u,v in T)]

z,y=d['base_extension'],d['second_extension']
assert len(z)==len(y)==n and z[:m]==y[:m]
assert all(z[u]!=z[v]and y[u]!=y[v]for u,v in A) and z[p]!=y[p]
S=extend(A,z[:m])
assert len(S)==5 and {(s[0],s[p-m],s[q-m])for s in S}=={(4,5,5),(5,4,4)}
assert not extend(E,z[:m])
assert [len(extend(A,t))for t in d['menu']]==[0]*12+[158,16]
assert [len(extend(E,t))for t in d['menu']]==[0]*12+[120,10]
print('38/214, planar pages 106+108, complete nine-word; equality on hues 4 and 5; five extensions cut')
