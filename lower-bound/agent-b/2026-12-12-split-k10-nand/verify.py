from itertools import combinations
from pathlib import Path
import json
from rotation_replay import edge,verify_pages

D=Path(__file__).parent
P0=[(0,1),(2,3)]
V=set(range(12));U=V-{1,3}
def fold(v):return 0 if v==1 else 2 if v==3 else v
def connected(Q,A,u,v):
    adj={x:set()for x in A}
    for x,y in Q:
        if {x,y}<=A:adj[x].add(y);adj[y].add(x)
    S={u};L=[u]
    for x in L:
        for y in adj[x]-S:
            S.add(y);L.append(y)
    return v in S

for d in json.loads((D/'certificate.json').read_text()):
    P=verify_pages(d);F=P[0]|P[1];pins=set(d['pins'])
    assert d['n']==12 and d['axes']==[[0,1],[2,3]] and len(pins)==2 and pins.isdisjoint({0,1,2,3})
    assert len(F)==45
    FF={edge(fold(x),fold(y)): (x,y) for x,y in F}
    assert set(FF)==set(combinations(sorted(U),2)) and len(FF)==len(F)
    for Q in P:
        for a,b in P0:assert not connected(Q,V-pins,a,b)
    N=d['modes'];assert set(N)=={'00','01','10'}
    for mode,w in N.items():
        assert len(w)==12 and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in F)
        assert mode==''.join(str(int(w[a]==w[b]))for a,b in P0)
    for (u,v),e in FF.items():
        w=dict(zip(sorted(U-{v}),range(9)));w[v]=w[u]
        new=[w[fold(z)]for z in sorted(V)]
        assert all(new[a]==new[b]for a,b in P0)
        assert all(new[a]!=new[b]for a,b in F-{e})
    print('12/45: exact NAND, two actual pins, every edge-deletion escape')
