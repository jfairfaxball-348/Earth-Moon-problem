"""Check the native tiny shared-mark OR/at-most-one board if the search found it."""
import json
from pathlib import Path
from itertools import combinations
from rotation import rotation,e
d=json.loads(Path(__file__).with_name('certificate.json').read_text())
a=[set(map(tuple,p)) for p in d['pages']];n=d['n'];assert n==11
for p,r in zip(a,d['rot'],strict=True):assert len(r)==n;rotation(r,p)
E=set(a[0])|set(a[1]);assert not a[0]&a[1]
assert len(E)==49 and set(combinations(range(8),2))<=E and set(combinations(range(8,11),2))<=E
F=d['flags'];assert F==[[1,8],[1,9],[2,10]]
for x,y in F:assert {v for v in range(8) if e(v,y)not in E}=={0,x}
# A cold tip uses one of two common backing hues, so at least one tip
# is marked. The two mark-1 tips are adjacent, so not both mark-1.
assert set(map(int,d['words']))=={1,2,4,5,6}
for m,w in d['words'].items():
 assert len(w)==11 and all(0<=c<9 for c in w)
 assert all(w[u]!=w[v]for u,v in E)
 assert int(m)==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(F))
w=list(range(8))+[1,0,2];assert all(w[u]!=w[v]for u,v in E)
print('native 11/49 exact-eight, five exact nine-palette masks and conditional same-mark XOR')
