"""Portable exact disjoint NAND with the literal restored K10 proof."""
from itertools import combinations
from pathlib import Path
import json
from rotcheck import e,planar_rotation
D=json.loads(Path(__file__).with_name('charts.json').read_text())
for d in D:
    n=d['n'];Q=[set(map(tuple,p))for p in d['pages']];F=set.union(*Q);p,q=[tuple(f)for f in d['flags']]
    assert n==12 and len(F)==45 and not Q[0]&Q[1] and not {p,q}&F and len(set(p+q))==4
    for W,U in zip(Q,d['rot']):planar_rotation(n,W,U)
    J={u:u for u in range(n)}
    for x,y in (p,q):J[y]=x
    V=set(J.values());assert len(V)==10
    R={e(J[u],J[v])for u,v in F};assert R==set(combinations(sorted(V),2))
    assert set(d['modes'])=={'00','01','10'}
    for k,w in d['modes'].items():
        assert len(w)==n and all(0<=c<9 for c in w)and all(w[u]!=w[v]for u,v in F)
        assert str(int(w[p[0]]==w[p[1]]))+str(int(w[q[0]]==w[q[1]]))==k
    phase=[[sum(u in g for g in P)for u in p+q]for P in Q]
    assert phase==d['phase']
    print('Native sparse two-split K10',n,len(F),'pages',tuple(map(len,Q)),'ports',p,q,'active degrees',phase)
