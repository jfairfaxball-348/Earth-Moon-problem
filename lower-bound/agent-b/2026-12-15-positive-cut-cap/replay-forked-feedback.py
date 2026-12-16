"""Verify native reciprocal spokes, two explicit modes, and the residual demand argument."""
from itertools import combinations
from pathlib import Path
import contextlib,io,runpy
ROOT=Path(__file__).resolve().parent
with contextlib.redirect_stdout(io.StringIO()):
    env=runpy.run_path(str(ROOT/'replay-positive-transfer.py'))
globals().update({a:env[a]for a in ('load','verify','colour','edge','pairs','mapped','T','Pt','F')})
H=load(ROOT/'two-demand-positive-transfer.json')
Eh,Ph=verify(H,(21,99),[50,49]);Fh=pairs(H['missing'])
assert H['pairs']==[[17,18],[19,20]]
for a,b in H['pairs']:
    assert all(int((u,a) in Eh)+int((u,b) in Eh)==1 for u in range(17))
D=load(ROOT/'forked-positive-feedback.json')
E,P=verify(D,(51,277),[138,139]);M=list(map(dict,D['maps']))
assert len(M)==2
wires=[(12,1),(1,15)]
assert list(map(tuple,D['wires']))==wires
seams=[[(12,17),(1,18)],[(1,19),(15,20)]]
for i,m in enumerate(M):
    assert set(m)==set(range(19)) and len(set(m.values()))==19
    assert (m[17],m[18])==wires[i]
    assert tuple(m[u]for u in T['outgoing'])==tuple(H['pairs'][i])
    assert set(m.values())&set(range(21))==set(wires[i])|set(H['pairs'][i])
    for j in range(2):
        p=mapped(Pt[j],m)
        assert p&Ph[j]=={seams[i][j]}
        assert not p & Ph[1-j]
assert set(M[0].values())&set(M[1].values())=={1}
for j in (0,1):
    assert P[j]==Ph[j]|mapped(Pt[j],M[0])|mapped(Pt[j],M[1])
left=set(combinations(range(3,10),2))
left_cut={(3,9),(4,9),(6,8),(7,9),(8,9)}
assert left-Eh==left_cut
right=set(combinations([10,11,13,14,15,16],2))
cap_right={(11,13),(13,14)}
aliases={(10,15):(10,12),(15,16):(12,16)}
assert right-Eh==cap_right|aliases.keys()
assert all(f in Eh for f in aliases.values())
assert {(0,2),(3,10)}<=Eh
assert {(0,v)for v in range(4,10)}<=Eh
assert {(0,v)for v in [11,14,15,16]}<=Eh
assert {(2,v)for v in [10,11,13,14,15,16]}<=Eh
Q=left_cut|cap_right|{(0,13)}
assert pairs(D['residual_screen'])==Q<=Fh
assert Q.isdisjoint({(1,12),(1,15),(12,15)})
for h,w in D['controls'].items():
    colour(w,51,E);z={f for f in Fh if w[f[0]]==w[f[1]]}
    if h=='dormant':
        assert not z and len(set(w[17:21]))==4
    else:
        assert h=='both-returns-with-distinct-active-hub'
        assert w[17]==w[18]!=w[19]==w[20]
        assert z=={(1,12),(1,15),(12,15),(0,13)}
        for m in M:
            assert {f for f in F if w[m[f[0]]]==w[m[f[1]]]}=={(1,12)}
assert len(D['controls'])==2
print('51/277 fork: sharp two off-return hub demands under distinct dual activation')
