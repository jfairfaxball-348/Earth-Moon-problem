"""Sanity-check the finite examples and labelled 13-vertex donor."""
import collections
import itertools as it
import json
from pathlib import Path

def cost_floor(n,E):
    adj=[set() for _ in range(n)]
    for u,v in E:adj[u].add(v);adj[v].add(u)
    best=99;alpha=0
    def walk(S,N,free):
        nonlocal best,alpha
        if S:
            best=min(best,len(N)-len(S)-5)
            alpha=max(alpha,len(S))
        while free:
            u=free.pop()
            walk(S|{u},N|adj[u],free-adj[u])
    walk(set(),set(),set(range(n)))
    return best,alpha

d=json.loads(Path(__file__).with_name('control13.json').read_text())
E={tuple(e) for e in d['edges']}
assert d['n']==13 and len(E)==61
assert min(sum(u in e for e in E) for u in range(13))==8
assert cost_floor(13,E)[1]==2
C=collections.Counter(cost_floor(13,E-{e})[0] for e in E)
assert C=={0:6,1:45,2:10}
for m in (5,7,9,11):
    n=6+m;U=set(range(6));R=set(range(6,n))
    E=set(it.combinations(range(6),2))|set(it.product(sorted(U),sorted(R)))
    E|={tuple(sorted((6+i,6+(i+1)%m))) for i in range(m)}
    assert len(E)==15+7*m
    assert 5*n-5-len(E)==10-2*m
    for edge in ((0,1),(0,6),(6,7)):
        assert edge in E
        assert cost_floor(n,E-{edge})[0]>=0
print('three deletion orbits verified at four odd-rim orders; the 13-vertex donor:',C)
