"""Independently verify the literal degree-nine and alpha-three hypotheses."""
import base64
import gzip
import itertools as I
import json
import sys
from pathlib import Path

D=json.loads(gzip.decompress(base64.b85decode(''.join(Path(sys.argv[1]).read_text().split()))))
F=set(map(tuple,D['donor']['edges']))
V=range(28)
S=D['supports']
B=list(I.combinations(V,4))
assert len(D['targets']) == 199
assert len({tuple(z['key']) for z in D['targets']}) == 199
for z in D['targets']:
    E=F|set(I.combinations((25,26,27),2))
    E|={(u,25+i) for i,k in enumerate(z['key']) for u in S[k]}
    assert len(E)==156 and all(0<=u<v<28 for u,v in E)
    assert min(sum(v in f for f in E) for v in V)==9
    assert all(any(f in E for f in I.combinations(q,2)) for q in B)
print('All 199 exact-ten quota targets have order 28, alpha<=3 and min degree 9.')
