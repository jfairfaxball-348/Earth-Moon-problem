"""Replay the geometric certificates and the premises of the colour proofs."""
from itertools import combinations, product
from pathlib import Path
import json
from rotation_replay import edge, verify_pages

D = Path(__file__).parent
K = lambda U: set(combinations(sorted(U), 2))
J = lambda X,Y: {edge(x,y) for x,y in product(X,Y)}
C = lambda W: {edge(a,b) for a,b in zip(W,W[1:] + W[:1])}
def body(H,R): return K(H) | J(H,R) | C(R)
def proper(w,F,n):
    assert len(w) == n and set(w) == set(range(9))
    assert all(w[a] != w[b] for a,b in F)
def reachable(start, es, pins):
    adj = {}
    for u,v in es:
        if {u,v} & pins: continue
        adj.setdefault(u,set()).add(v)
        adj.setdefault(v,set()).add(u)
    out = {start}; todo = [start]
    for u in todo:
        for v in adj.get(u,()):
            if v not in out:
                out.add(v); todo.append(v)
    return out

a = json.loads((D/'two-pin-six.json').read_text())
P = verify_pages(a); F = P[0] | P[1]
u,v = a['seam']; p = a['control']; R = set(a['readouts']); U = set(a['old_labels'])
assert (a['n'], u, v, p) == (18,0,6,11) and R == set(range(12,18)) and U == set(range(11))
assert F == body(range(6),list(range(6,11))) | J({p},U-{u,v}) | K(R|{u,v})
assert (len(P[0]),len(P[1])) == (45,41)
assert R.isdisjoint(reachable(p,F,{u,v}))
for pin,k in [(u,'word_u'),(v,'word_v')]:
    w=a[k]; proper(w,F,18)
    assert w[p] == w[pin] and len({w[i] for i in R|{p}}) == 7
print('18/86: two spherical pages, seven distinct port hues, both pin matches extend')

b = json.loads((D/'three-pin-five.json').read_text())
P = verify_pages(b); F = P[0] | P[1]
p = b['control']; R = set(b['readouts']); S = set(b['common_anchor_hues']); pins = set(b['pins'])
H = [0,1,2,5,6,7]; W = [8,9,10,11,12]; U = set(H+W)
assert b['n']==17 and len(F)==83 and p==4 and R=={3,13,14,15,16} and S=={1,6,11} and pins=={0,1,2}
assert F == body(H,W) | J({p},U-S) | J(R,S) | K(R) and K(S)<=F
assert all(R.isdisjoint(reachable(p,Q,pins)) for Q in P)
w=b['word9']; proper(w,F,17)
assert len({w[i] for i in R|{p}})==6 and w[p] in {w[i] for i in S}
print('17/83: two spherical pages, six distinct port hues after a three-pin page separation')
