"""Replay the exact-ten bound of the weighted noncycle target (stdlib)."""
import itertools as it
import json
from pathlib import Path

q = json.loads(Path(__file__).with_name('target-26-143.json').read_text())
E = {tuple(f) for f in q['edges']}
D = {tuple(f) for f in q['donor_edges']}
n = q['n']
v = q['donor_order']
assert (n, len(E), v, len(D)) == (26, 143, 24, 108)
assert all(0 <= a < b < n for a, b in E)
B = []
t = 0
for s in q['weights']:
    B.append(tuple(range(t, t+s)))
    t += s
assert t == v

def edge(a,b):
    return tuple(sorted((a,b)))

C = set()
for x in B:
    C.update(it.combinations(x,2))
for i,j in q['base_edges']:
    C.update(edge(a,b) for a,b in it.product(B[i],B[j]))
assert C == D
n0, n1 = map(set, q['omissions'])
assert n0.isdisjoint(n1) and len(n0) == len(n1) == 7
for x in (n0,n1):
    assert all(edge(a,b) in D for a,b in it.combinations(x,2))
U = set(range(v))
assert E == (D | {(a,v) for a in U-n0} | {(a,v+1) for a in U-n1} | {(v,v+1)})
assert len(U-(n0|n1)) == 10
assert all(any(edge(a,b) in D for a,b in it.combinations(S,2))
           for S in it.combinations(range(v),4))
assert any(all(edge(a,b) not in D for a,b in it.combinations(S,2))
           for S in it.combinations(range(v),3))
# The two literal adjacent probes can each share their hue with
# at most one donor vertex; every other hue covers at most three.
assert 2*2 + 7*3 < n
for W, k, F, size in [(q['colouring10'],10,E,n),(q['donor_eight'],8,D,v)]:
    assert len(W)==size and set(W)==set(range(k))
    assert all(W[a]!=W[b] for a,b in F)
print('26/143: exact ten by colour-class capacity; proper ten-colouring checked')
print('24/108 donor: exact eight; two disjoint seven-label omission cliques')
print('This replay does not claim biplanarity.')

critical = json.loads(Path(__file__).with_name('edge-critical-words.json').read_text())
assert set(critical) == {f'{a}-{b}' for a,b in E}
for a,b in E:
    w = list(map(int, critical[f'{a}-{b}']))
    assert len(w)==n and set(w)==set(range(9))
    assert w[a]==w[b] and all(w[u]!=w[v] for u,v in E-{(a,b)})
print('Every single-edge deletion admits nine colours; this labelled target is edge-critical.')
