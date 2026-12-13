#!/usr/bin/env python3
"""Check the complete augmented graph and a Hall conflict on a true source word."""
from pathlib import Path
from itertools import combinations
import json
from rotation import edges
from controls import geom,word
from shared_chains import chain
P=Path(__file__).resolve().parent
for d in json.loads((P/'receivers.json').read_text()):
    old=d['source'];n=old['n'];E=geom(d);word(d,E,9)
    chain(old,{'small':old['small'],'wide':old['wide']})
    oldE=edges(old['edges'],n)
    assert oldE=={(u,v)for u,v in E if v<n}
    H=list(range(n,d['n']));assert len(H)in (2,3)
    assert set(combinations(H,2))<=E and all((old['hub'],x)in E for x in H)
    w=d['conflict_word'];assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in oldE)
    V=[set(range(9))- {w[u]for u,y in E if y==v and u<n}for v in H]
    assert all(V) and len(set.union(*V))<len(H)
    assert all(len(a|b)>=2 for a,b in combinations(V,2)) if len(H)==3 else True
    print('Native exact-nine adjacent receivers',d['n'],len(E),'old lists',list(map(sorted,V)))
