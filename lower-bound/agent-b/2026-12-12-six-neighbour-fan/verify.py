"""Independently check the fan obstruction and the positive native two-layer boards."""
from itertools import combinations
from pathlib import Path
import json
from rotation_replay import verify_pages
from disk_census import H, edge, kuratowski

d=json.loads(Path(__file__).with_name('boards.json').read_text())
C=lambda V:set(combinations(sorted(V),2))
R={0,2,4}
core=d['root_exterior']
A,B=verify_pages(core)
J={edge(*p) for p in core['edges']}
cut={(0,6),(2,7),(4,8)}
assert A|B==J==H-cut and (len(A),len(B))==(19,27)
assert {f for f in A if set(f)&R}==C(R)
assert not B&C(R)
tails=set(range(11))-R
assert C(tails)<=J
for r,L in ((0,{1,5,6}),(2,{1,3,7}),(4,{3,5,8})):
    assert {u for u in tails if edge(r,u)not in J}==L
word=core['word9']
assert len(word)==11 and len(set(word))==8 and all(word[u]!=word[v]for u,v in J)
print('Native 11/46 genuine detached root triangle: 19+27, exact eight, 2-of-3 activation under nine colours.')

A,B=verify_pages(d['sharpness'])
S=set(range(5));cy={edge(i,(i+1)%5) for i in S}
assert A==cy|{edge(u,p)for u in S for p in (6,7)}
assert B==(C(S)-cy)|{(u,5)for u in S}
assert C(range(6))<=A|B
print('Sharp five-leaf fan has a literal 15+10 split.')

branch={(1,3),(1,4),(1,5),(2,4),(2,5),(3,6),(4,6),(5,6)}
subdivision=branch|{(0,2),(0,3)}
C6={edge(i,(i+1)%6)for i in range(6)}
assert subdivision<=C(range(7))-C6-{(0,6),(1,6)} and kuratowski(subdivision)
print('Six-leaf fan forces the displayed one-subdivision of K3,3.')

V=set(range(11))
for k in (3,4,5):
    for X in combinations(sorted(V),k):
        Y=V-set(X)
        assert any(all(edge(u,v)in H for u in U for v in W)
                for U in combinations(X,3) for W in combinations(sorted(Y),3))
pairs={(0,5),(2,3),(3,4),(4,5)}
for k in (0,1,2):
    for X in combinations(sorted(V),k):
        if all(set(f)&set(X)for f in pairs):
            assert set(X)=={3,5}
S={1,6,7,8,9,10}
assert C(S|{4})<=H and {edge(u,v)for u in (3,5)for v in S}<=H
for r in (0,2,4):
    restored=H|{f for f in C6 if r in f}
    assert any(C(U)<=restored for U in combinations(range(11),9))
print('957 cut checks plus private pairs force the prohibited six-fan in the old prism.')
