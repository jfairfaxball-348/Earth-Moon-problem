#!/usr/bin/env python3
"""Check the actual comparative cover and the premises of the 155-edge exclusion."""
import json
from itertools import combinations
from pathlib import Path
K=lambda U:set(combinations(sorted(U),2))
e=lambda a,b:tuple(sorted((a,b)))
D=Path(__file__).parent
data=json.loads((D/'examples.json').read_text())
for d in data:
    A=set(range(10));R=set(range(10,20));B=set(range(20,28));W=R|B
    F=set(map(tuple,d['edges']));p=d['shared_head'];q,z=d['other_heads'];t=tuple(d['t'])
    assert len(F)==len(d['edges']) and d['n']==28 and len(set(t)|{p,q,z})==5
    assert K(A)-F=={t,e(p,q),e(p,z)} and K(B)<=F
    assert all(any(e(u,a)in F for a in t)for u in R)
    assert all(a in set(t)|{p,q,z}for a,b in F if a in A and b in W)
    H=K(R)-F;assert H==set(map(tuple,d['sleeve_non_edges']))
    assert all(not K(U)<=H for U in combinations(R,3))
    Q=H|{e(p,q),e(p,z)}
    assert all(any(e(b,v)in F for v in k)for b in B for k in Q)
    assert all(any(e(a,b)in F for a in J for b in L)for J in (e(p,q),e(p,z))for L in H)
    assert e(q,z) in F
    w=d['word10'];assert set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in F)
    # If t agrees, two sleeve gaps match. Otherwise a p-headed gap and at
    # least one sleeve gap match. They must all avoid the 8 real bank hues,
    # but those two matches cannot share the spare: sleeve alpha is 2,
    # or there is a literal edge between the head and sleeve matches.
    if len(F)==155:
        N={a for a in W if e(q,a)in F}
        assert N=={a for a in W if e(z,a)in F} and len(N)==3
        # Gains over three per exterior vertex as a function of the number
        # of old frame components. Heavy components use >=2 of the three
        # common leaf neighbours; all others use one and have a pendant.
        for old_comps,expected in [(1,1),(2,3),(3,4)]:
            seen=[]
            for heavy in range(2):
                for light in range(4):
                    if 2*heavy+light<=3:
                        seen.append(heavy*old_comps+light*min(1,old_comps-1))
            assert max(seen)==expected
        print('28/155 exact ten; three-spoke shared-leaf obstruction applies')
    else:
        assert len(F)==154
        print('28/154 exact ten; no planar split claimed')
