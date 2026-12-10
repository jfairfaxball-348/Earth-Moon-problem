from itertools import combinations
from pathlib import Path
import json
from rotation import rotation,e

D=json.loads(Path(__file__).with_name('certificate.json').read_text())
C=set(range(5));K=set(range(5,10));V=K|{0,3,4}
old=set(combinations(sorted(K),2))|{e(u,(u+1)%5)for u in C}|{e(u,v)for u in C for v in K}
head=old|{e(10,v)for v in V}
assert len(old)==40 and len(head)==48
for name in ('head','copy'):
    A=D[name];P=[set(map(tuple,p))for p in A['pages']];F=P[0]|P[1]
    assert not P[0]&P[1]
    for r,p in zip(A['rot'],P,strict=True):
        assert len(r)==A['n'];rotation(r,p)
    assert A['virtual8']==sorted(V) and A['trigger']==[0,2] and A['spare']==10
    assert (0,3) not in F and (2,3) in F
    # Under the trigger 0=2, that last actual edge proves 0 differs
    # from 3. The C5 edges 0-4 and 3-4 supply the other inequalities.
    # The five universal names are distinct from all three. The root
    # therefore uses the remaining ninth hue.
    assert {(0,4),(3,4)}<=F
    if name=='head':
        assert A['n']==11 and F==head
        assert A['ghost_edges']==[[5,10]]
        for p,r in zip(P,A['ghost'],strict=True):rotation(r,p|{(5,10)})
    else:
        assert A['n']==12 and A['copy']==11 and A['name']==5
        assert F==head|{e(11,v)for v in (V-{5})|{10}}
        # The copy sees the seven other names and the root spare.
    for k,key in ((8,'word8'),(9,'active9')):
        w=A[key]
        assert len(w)==A['n'] and set(w)==set(range(k))
        assert all(w[u]!=w[v]for u,v in F)
        if k==9:
            assert w[0]==w[2] and len({w[v]for v in V})==8 and w[10] not in {w[v]for v in V}
            if name=='copy':assert w[11]==w[5]
        else:
            assert w[0]!=w[2]
    # K5 joined to an odd cycle needs eight hues; the positive eight-word
    # therefore proves exact ordinary rank eight for both boards.
print('native 11/48 conditional virtual palette and open rail; native 12/56 deterministic name copy')
