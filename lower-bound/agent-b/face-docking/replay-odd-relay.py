"""Replay the union of A's odd chord and B's relay with a joint strict word."""
import itertools
import json
from pathlib import Path
import sys
from replay import rotations, clique8

dir=Path(__file__).resolve().parent
d=json.loads(Path(sys.argv[1]).read_text())
r=json.loads((dir/d['relay']).read_text())
E=set(map(tuple,d['edges']));R=set(map(tuple,r['edges']));n=d['n'];b=31
assert d['status']=='CONTROL' and n==37 and len(E)==len(d['edges'])==205
assert E==R|{(33,34)} and (33,34)not in R and (33,35)in R
assert all(0<=u<v<n for u,v in E)
P=[set(map(tuple,p))for p in d['pages']];Q=[set(map(tuple,p))for p in r['pages']]
assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==E
assert P[0]==Q[0] and P[1]==Q[1]|{(33,34)} and list(map(len,P))==[104,101]
for p,r in zip(P,d['rot']):rotations(p,r,n)
assert not clique8(E,n)
w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
s=d['blocked'];assert len(s)==b and set(s)==set(range(9)) and all(s[u]!=s[v]for u,v in E if v<b)
A=[set(range(9))-{s[u]for u in range(b)if (u,v)in E}for v in range(b,n)]
assert A==[{2},{0,1,2},{0,1,2},{0,1},{2},{0,4,5}]
T={(u-b,v-b)for u,v in E if u>=b}
assert T=={(0,1),(1,2),(1,3),(2,3),(2,4)}
def count(F):
    return sum(all(z[u]!=z[v]for u,v in F)for z in itertools.product(*A))
assert count(T)==0 and all(count(T-{e})==6 for e in T)
print('37/205, 104+101, nine-word; each of the five comparison deletions restores six extensions')
