#!/usr/bin/env python3
import json
from pathlib import Path
from itertools import product,combinations
from rotation_replay import edge,verify_pages

def E(d):
    Q={edge(*x)for x in d['edges']}
    assert len(Q)==len(d['edges'])
    return Q

def proper(w,H,n):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in H)

d=json.loads(Path(__file__).with_name('graphs.json').read_text())
A=d['tile'];old=A['old_source']
P=verify_pages(A);Q=verify_pages(old)
H=E(A);G=E(old)
assert P[0]|P[1]==H and Q[0]|Q[1]==G
assert len(G)==59 and len(H)==57
f,g=map(tuple,A['ports']);a,b=A['ports_pages']
assert (f,g)==((0,9),(1,8)) and a!=b
assert G==H|{f,g} and Q[a]==P[a]|{f} and Q[b]==P[b]|{g}
HH=set(range(7))
c5={(7,8),(8,9),(9,10),(10,11),(7,11)}
assert H==(set(combinations(sorted(HH),2))|{(u,v)for u in HH for v in range(7,12)}|c5)-{(0,1),(0,7),f,g}
assert (10,11)in H and all((u,v)in H for u in HH for v in (10,11))
proper(A['word9'],H,12)
assert A['roots']==[9,8] and A['tails']==[0,1]
F=[tuple(p)for p in A['controls']+A['ports']]
assert F==[(0,1),(0,7),(0,9),(1,8)]
actual=set()
for q,w in A['port_table']:
    proper(w,H,12)
    assert tuple(w[x]==w[y]for x,y in F)==tuple(q)
    actual.add(tuple(q))
want={(True,False,False,False)}|{(False,*u)for u in product((False,True),repeat=3)if any(u)}
assert actual==want
for s in d['chains']:
    k=s['panels'];n=s['n'];assert n==11*k+1
    U=verify_pages(s)
    maps=[dict(m)for m in s['panel_maps']]
    C=[set(),set()]
    for i,m in enumerate(maps):
        assert set(m)==set(range(12)) and len(set(m.values()))==12
        for j in range(i):
            assert set(m.values())&set(maps[j].values())==({m[9]}if j==i-1 else set())
        if i:assert m[9]==maps[i-1][8]
        for h in (0,1):C[h]|={edge(m[u],m[v])for u,v in P[h^(i%2)]}
    assert set().union(*(set(m.values())for m in maps))==set(range(n))
    for i,(h,(u,v)) in enumerate(s['actual_bridges']):
        assert h==b^(i%2)==a^((i+1)%2)
        assert (u,v)==edge(maps[i][1],maps[i+1][0])
        C[h].add((u,v))
    assert C==U and C[0]|C[1]==E(s) and len(E(s))==58*k-1
    proper(s['word9'],E(s),n)
    print(f'{n}/{len(E(s))} exact-nine open chain, with bridge ownership alternating')
