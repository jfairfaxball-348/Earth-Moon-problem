"""Independently audit all six-site partitions and the physical reserve."""
from pathlib import Path
from itertools import combinations
import json
from rotcheck import e,planar_rotation
d=json.loads(Path(__file__).with_name('chart.json').read_text())
n=d['n'];Q=[set(map(tuple,q))for q in d['pages']];F=set.union(*Q);a,b=d['groups'];S=a+b;K=d['core'];g=tuple(d['held'])
assert n==14 and len(F)==45 and not Q[0]&Q[1] and len(S)==6
for f,r in zip(Q,d['rot']):planar_rotation(n,f,r)
assert set(F&set(combinations(sorted(K),2)))==set(combinations(sorted(K),2))
assert {h for h in F if set(h)<=set(S)}=={g} and g in F
for T in (a,b):assert all(any(e(u,v)in F for v in T)for u in K)
for u,h in d['port_owner'].items():assert all(int(u)not in edge for edge in Q[1-h])
def partitions(w):
    if len(w)==6:yield ''.join(map(str,w));return
    for c in range(max(w,default=-1)+2):yield from partitions(w+[c])
def code(w):
    D={}
    return ''.join(str(D.setdefault(w[x],len(D)))for x in S)
P=set(partitions([]));assert len(P)==203
for f,expected in [(F-{g},P-{'000111'}),(F,{k for k in P-{'000111'} if k[S.index(g[0])]!=k[S.index(g[1])]})]:
    fun=d['states_released' if len(f)==44 else 'states_retained']
    assert set(fun)==expected
    assert all(code(w)==k and len(w)==14 and all(0<=v<9 for v in w)and all(w[x]!=w[y]for x,y in f)for k,w in fun.items())
    print('Independently certified',len(fun),'six-site partitions, edge count',len(f))
# Missing distinct monochromatic triples forbid their two hues at the K8.
# The other missing cases have the two actual reserve endpoints equal.
