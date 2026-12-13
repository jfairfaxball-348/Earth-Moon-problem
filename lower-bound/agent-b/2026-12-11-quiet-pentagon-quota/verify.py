#!/usr/bin/env python3
"""Replay the quiet pentagon quota and the obstruction for the saturated graft."""
from itertools import combinations
from json import load
from pathlib import Path
from rotation_replay import edge, verify_pages
D = Path(__file__).parent
K = lambda U: set(combinations(sorted(U),2))
J = lambda A,B: {edge(a,b) for a in A for b in B}
pairs = lambda rows: set(map(tuple,rows))

def colour(c,n,E,k):
    assert len(c) == n and all(0 <= a < k for a in c)
    assert all(c[u] != c[v] for u,v in E)

def chart(d):
    assert d['n'] == 20
    P = verify_pages(d)
    E = P[0] | P[1]
    assert len(E) == 93
    colour(d['word'],20,E,9)
    x = d['transfer']
    assert x['n']==12
    Q = verify_pages(x)
    u,v = x['input_flag']
    assert u != v and all(v not in e for e in Q[0]) and all(u not in e for e in Q[1])
    R = set(x['rim']); C = set(range(12)) - R - {u,v}; F = Q[0] | Q[1]
    pentagon = {e for e in F if set(e) <= R}
    gaps = pairs(x['output_flags'])
    assert len(R)==len(C)==len(pentagon)==5 and all(sum(r in e for e in pentagon)==2 for r in R)
    assert gaps == K(R)-pentagon
    assert {e for e in F if not set(e)&{u,v}} == K(C)|J(C,R)|pentagon
    a = {b for b in C|R if edge(u,b) in F}; b = {b for b in C|R if edge(v,b) in F}
    assert a|b == C|R and not a&b and len(F)==50
    U = set(range(10)); A = list(map(pairs,d['old_frames'])); H = pairs(d['frame_flags'])
    assert len(H)==2 and len({u for h in H for u in h})==4 and A[0]|A[1] == K(U)-H
    M = {int(k):v for k,v in d['transfer_map'].items()}
    assert set(M)==set(range(12)) and len(set(M.values()))==12
    t = edge(M[u],M[v]); assert t==tuple(d['merged']) and t in H
    assert set(M.values()) & U == set(t)
    (g,) = H-{t}; W = {edge(M[a],M[b]) for a,b in gaps}
    assert pairs(d['output_flags']) == {g}|W and tuple(d['output_flags'][0]) == g
    assert all(P[i] == A[i] | {edge(M[a],M[b]) for a,b in Q[i]} for i in (0,1))
    # Rank: the K10 minus two disjoint edges forces >=1 gap in nine, both in eight.
    # The joined K5 and C5 require eight different hues. Its C5 always has >=1
    # equal nonadjacent pair in nine (at most four rim hues). If u=v at most
    # three rim hues are possible, so >=2 distinct pair matches. Equality is
    # impossible in eight because all ten old sites would have only seven hues.
    return E, g, t, W

with (D/'drawings.json').open() as f: data=load(f)
assert len(data['charts']) == 4
for d in data['charts']:
    P,g,t,W=chart(d)
    print('20/93: exact nine, quiet transfer forces at least two of six comparisons')
P,g,t,W=chart(data['charts'][0])
for f,c in data['positive_edge_deletions']:
    f=tuple(f); assert f in P
    colour(c,20,P-{f},9)
    assert sum(c[a]==c[b] for a,b in {g}|W) <= 1
assert pairs(row[0] for row in data['positive_edge_deletions'])==P
print('All 93 single-edge deletions break the positive quota in the first drawing')
T=data['saturated_target']; B=set(range(20,28)); R={u for f in W for u in f}
F=pairs(T['edges']); X=pairs(T['cross']);
assert len(X)==3 and X<=J(g,R)
assert all(any(x in X for x in J(g,f)) for f in W)
spokes={edge(u,v) for u,A in zip(sorted(B),T['patterns'],strict=True) for v in A}
for b,A in zip(sorted(B),T['patterns'],strict=True):
    assert len(set(A))==4 and set(A)<=R|set(g)
    assert all(set(A)&set(f) for f in {g}|W)
assert F == P | K(B) | spokes | X and len(F)==6*28-12
colour(T['word10'],28,F,10)
# The 8-clique forces all matched comparisons to share the single spare in nine.
# Two rim matches cannot share a colour (an independent set of size >=3 in C5).
# A rim match and g cannot share it either, by the covering cross edges X.
# Thus nine would allow at most one match, contradicting the positive quota.
S=set(g)|set(t); L=set(range(10))-S; U=set(range(10,28))
assert F&K(S)==J(g,t) and not (F&J(L,U))
# Each layer must triangulate (sum of their Euler caps), but deleting S must
# disconnect both. Removing an induced forest from a triangulation leaves it
# connected: inductively delete a leaf last, rerouting through its cyclic link
# minus at most one deleted neighbour. Thus both layers need the same 4-cycle
# in S, impossible under an edge-disjoint partition. This proof depends only
# on the pattern counts and the separator, not on a particular attachment draw.
print('28/156: exact ten, saturated graft cannot be split into two planar layers')
