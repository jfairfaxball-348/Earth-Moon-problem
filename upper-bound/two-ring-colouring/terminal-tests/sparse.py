"""Construct the two sparse blocks and check a 10-colouring after gluing.
The short lower-bound and geometry proofs are given in the note."""
from itertools import combinations
import json

if not __debug__:
    raise SystemExit("Use Python with assertions enabled.")

def edge(a,b):
    return tuple(sorted((a,b)))

def block(extra):
    U, V = range(4,11),range(11,18)
    edges = {(0,2),(1,3)}
    for W,(a,b),(x,y),cut in [(U,(0,1),(2,3),6 if extra else 1),
                              (V,(2,3),(0,1),1)]:
        edges.update(combinations(W,2))
        for i,v in enumerate(W):
            edges.update([edge(v,x),edge(v,y),edge(v,a if i<cut else b)])
    if extra:
        edges.add((0,3))
    return edges

def verify(E,w):
    assert all(w[u]!=w[v] for u,v in E)

X,E = block(True),block(False)
x01 = [1,2,2,0,3,4,5,6,7,8,1,0,3,4,5,6,7,8]
e00 = [2,0,3,1,0,2,4,5,6,7,8,1,3,4,5,6,7,8]
equal = [0,0,1,1,2,3,4,5,6,7,8,2,3,4,5,6,7,8]
for H,w in [(X,x01),(X,equal),(E,e00),(E,equal)]:
    verify(H,w)
mapping = [0,1,3,11]+list(range(18,32))
J = X | {edge(mapping[a],mapping[b]) for a,b in E}
w = x01[:]
w[11] = 9
rename = dict(zip(e00[:4],[w[u] for u in mapping[:4]]))
rename.update({i:i for i in range(4,9)})
w += [rename[c] for c in e00[4:]]
assert len(w) == 32 and set(w) == set(range(10))
assert (len(X),len(E),len(J)) == (87,86,171)
verify(J,w)
with open('sparse.json','w') as f:
    json.dump(dict(X=sorted(X),E=sorted(E),join=sorted(J),word=w),f)
print('Sparse 32-vertex join verified',len(J),'edges, 10-colouring')
