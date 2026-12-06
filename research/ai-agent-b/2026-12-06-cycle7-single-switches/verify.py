"""A short literal palette replay for ten-critical C7[K4]."""
import itertools as it
import json
from pathlib import Path

P=Path(__file__).resolve().parent
n=28
U=set(it.combinations(range(n),2))
def linked_blocks(a,b):return a==b or (a-b)%7 in (1,6)
E={(u,v) for u,v in U if linked_blocks(u//4,v//4)}
assert len(E)==154 and len(U-E)==224
# Every independent set has at most three vertices: one per bank,
# with no adjacent banks. The cycle really permits triples.
inds=[S for S in it.combinations(range(7),3) if not any(linked_blocks(a,b) for a,b in it.combinations(S,2))]
assert inds and all(any(linked_blocks(a,b) for a,b in it.combinations(S,2)) for S in it.combinations(range(7),4))
assert n>9*3
T=json.loads((P/'ten.json').read_text())
assert len(T)==n and all(0<=c<10 for c in T) and all(T[u]!=T[v] for u,v in E)
L=json.loads((P/'palettes.json').read_text());assert {tuple(d['deleted']) for d in L}=={(0,1),(0,4)}
for d in L:
    H=E-{tuple(d['deleted'])};assert not d['residual']
    X=d['palettes'];assert X
    for c in X:assert len(c)==n and all(0<=v<9 for v in c) and all(c[u]!=c[v] for u,v in H)
    assert all(any(c[u]!=c[v] for c in X) for u,v in U-E)
print('all',len(E)*len(U-E),'single replacements covered by two symmetry orbits')
