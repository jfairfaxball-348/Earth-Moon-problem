"""Literal local templates and odd feedback; no solver needed."""
import contextlib
from itertools import product
from pathlib import Path
import io
import runpy

R = Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    env = runpy.run_path(str(R / 'replay-positive-transfer.py'))
globals().update({name: env[name] for name in ('load','edge','colour','verify','mapped','T','Et','Pt','F')})
g = [17,18] + T['outgoing']
assert g == [17,18,12,1]
assert (12,17) in Pt[0] and (1,18) in Pt[1]
H = F - {(1,12)}
V = load(R / 'cycle-local-templates.json')
assert {h: set(z) for h,z in V.items()} == {'0011':set('01'),'0012':{'1'},'0122':set('01'),'0123':set('01')}
for h,J in V.items():
    for z,w in J.items():
        colour(w,19,Et)
        rename = {}
        assert h == ''.join(str(rename.setdefault(w[v],len(rename))) for v in g)
        assert z == str(int(any(w[u]==w[v] for u,v in H)))
# The four possible adjacent interface bits under disjoint palettes.
assert {'0011':(1,1),'0012':(1,0),'0122':(0,1),'0123':(0,0)} == {
    h:(int(h[0]==h[1]),int(h[2]==h[3])) for h in V
}

D = load(R / 'odd-positive-transfer-cycle.json')
Ed,Pd = verify(D,(51,273),[135,138])
M = list(map(dict,D['maps']))
for i,m in enumerate(M):
    assert sorted(m) == list(range(19)) and len(set(m.values())) == 19
    assert [m[v] for v in range(17)] == list(range(17*i,17*(i+1)))
    assert (m[17],m[18]) == (M[i-1][12],M[i-1][1])
for j,p in enumerate(Pt):
    assert Pd[j] == set.union(*(mapped(p,m) for m in M))
Q = [(m[17],m[18]) for m in M]
B = [mapped(H,m) for m in M]
want = {''.join(z) for z in product('01',repeat=6)
        if all(z[i]=='0' or z[(i+1)%3]=='1' or z[i+3]=='1' for i in range(3))}
assert len(want) == 40 and set(D['words']) == want
for label,w in D['words'].items():
    colour(w,51,Ed)
    a = ''.join(str(int(w[u]==w[v])) for u,v in Q)
    b = ''.join(str(int(any(w[u]==w[v] for u,v in H0))) for H0 in B)
    assert label == a+b
assert sorted(s*(8-s) for s in range(1,8)) == [7,7,12,12,15,15,16]
print('51/273 odd positive-transfer cycle: all 40 exact modes, seven all-length templates')
