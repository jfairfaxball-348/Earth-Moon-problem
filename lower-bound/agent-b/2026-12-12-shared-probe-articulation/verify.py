"""Literal replay of the shared-probe colour argument and its articulation obstruction."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation_replay import edge,verify_pages
D=json.loads(Path(__file__).with_name('certificates.json').read_text())
def K(V):return {edge(u,v)for u,v in combinations(sorted(V),2)}
def E(s):return {edge(*a)for a in s}
d=D['graph']
F=E(d['edges'])
assert d['n']==34 and len(F)==187
C=set(range(6));rim=set(range(6,11));U=C|rim
H=K(C)|{edge(u,v)for u,v in product(C,rim)}|{(6,8),(6,9),(7,9),(7,10),(8,10)}
assert H==E(d['authority'])==F&K(U)
p=d['p'];miss=set(d['missed']);assert p==11 and miss=={2,3}
assert {u for u in U if edge(u,p)in F}==U-miss
assert len(F&K(U|{p}))==59
a,b=d['root_pair'];assert a==0 and edge(a,b)in F
tails=set()
for L,q in zip(d['tile_maps'],d['cover_probes'],strict=True):
    assert len(L)==10 and L[0]==p and L[1]==q and {L[8],L[9]}=={a,b}
    t=L[7];tails.add(t);Z=set(L)-{t}
    assert len(Z)==9 and K(Z)-F=={edge(p,q)}
    assert Z&U=={0} and {edge(m,q)for m in miss}<=F
    assert {edge(t,u)for u in Z-{a,b}}<=F
assert len(tails)==3 and K(tails)==E(d['track']) and K(tails)<=F
w=d['word10'];assert len(w)==34 and set(w)==set(range(10))
assert all(w[u]!=w[v]for u,v in F)
print('34/187 exact-ten colour argument and articulation obstruction on actual labels.')
for c in D['controls']:
    P=verify_pages(c)
    n=c['n'];A=P[0]|P[1]
    assert n==11 and len(A)==48 and A=={(u-1,v-1)for u,v in F if 1<=u<v<=11}
    o=set(c['outside']);q=c['probe'];r=set(c['missed'])
    assert all(len(set(f)&o)!=1 for f in P[0])
    assert ((q in o and not(r&o)) or (q not in o and r<=o))
print('Both real 11/48 separated authorities independently checked before restoring the shared hub.')
