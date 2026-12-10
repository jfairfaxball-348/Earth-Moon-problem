import json
from itertools import combinations
from pathlib import Path
from rotation import rotation, e

D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def check(d):
    p=[set(map(tuple,v)) for v in d['pages']]
    assert not p[0]&p[1]
    for q,r in zip(p,d['rot'],strict=True):
        assert len(r)==d['n'];rotation(r,q)
    return p[0]|p[1]
def clique(U):
    return set(combinations(sorted(U),2))
def mask(w,Q):
    return sum((w[u]==w[v])<<j for j,(u,v) in enumerate(Q))
def pin(w,Q):
    return all(w[u]==w[v] for u,v in Q)
def verifies_guard_OR(d,E):
    R,G,H=2,11,12;aliases=[(11,13),(2,14)]
    C=d['clique'];assert len(set(C))==8 and clique(C)<=E
    N=[{a if b==v else b for a,b in E if v in (a,b)}for v in range(d['n'])]
    U=sorted(set(range(d['n']))-set(C),key=lambda v:(-len(N[v]&set(C)),v))
    w=[-1]*d['n']
    for i,v in enumerate(C):w[v]=i
    def visit(j):
        if j==len(U):
            return int(pin(w,aliases) and w[R]!=w[G] and w[R]!=w[H])
        v=U[j];n=0
        for c in set(range(9))-{w[u]for u in N[v]}:
            w[v]=c;n+=visit(j+1);w[v]=-1
        return n
    assert not visit(0)
G=check(D)
assert D['n']==33 and len(G)==163
T=check(D['tile'])
assert len(T)==66
verifies_guard_OR(D['tile'],T)
# This is the actual positive spare exporter, not a colour alias.
C=set(range(15,23));Q=set(map(tuple,D['thin']))
assert Q==clique(C)|{e(2,v)for v in C-{15}}|{e(u,v)for u in (11,12)for v in (15,21,22)}
# Under its two aliases, the tile makes 11 or 12 take the hue of 2,
# and its own spoke to 15 excludes that last remaining shell hue at 2.
S=D['square'];A=set(map(tuple,S['edges']));M={int(u):v for u,v in D['map'].items()}
assert len(set(M.values()))==12 and set(M)==set(range(12))
assert set(M.values())&set(range(23))=={2,18}
assert set(map(M.get,S['R']))=={2,18}
assert list(map(M.get,S['L']))==[25,30]
assert set(S['L']).isdisjoint(S['R'])
assert e(*S['L']) in A and e(*S['R']) in A
B=clique(range(12))-A
assert len(A)==56 and all(not clique(V)<=B for V in combinations(range(12),3))
def matching(C):
    return len({u for a in C for u in a})==2*len(C)
assert not any(matching(m) for m in combinations(B,4))
J={e(u,v)for u in S['L']for v in S['R']}
MM=[m for m in combinations(B,3)if matching(m)]
assert len(MM)==16 and all(set(m)&J for m in MM)
# 8-colouring of the square core would need four disjoint pairs from B,
# and any 9-colouring has at least three such pairs and hence crosses J.
F={e(M[u],M[v])for u,v in A}
assert G==T|Q|F|{(18,25)}
assert D['comparisons']==[[25,2],[25,18],[30,2],[30,18]]
assert D['alias_pins']==[[11,13],[2,14]]
expected={1,4,8,9}
# Under the actual cross edge and the intersecting two distinct-colour
# palettes, these are the only four possible matching masks.
assert set(map(int,D['words']))==expected
for s,w in D['words'].items():
    assert len(w)==33 and set(w)==set(range(9))
    assert all(w[u]!=w[v] for u,v in G)
    assert pin(w,D['alias_pins'])
    assert w[2] not in {w[v]for v in C}
    assert mask(w,D['comparisons'])==int(s)
print('native 33/163 exact nine and spare-palette relay',sorted(expected))
bad={M[v] for v in (0,1,2,3,4,5,6,7,9)}
assert len(bad)==9 and clique(bad) <= G|{(18,30)}
