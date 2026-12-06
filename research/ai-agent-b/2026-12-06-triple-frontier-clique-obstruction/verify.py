"""Check all labelled eight-cliques directly in the repaired old graph."""
import collections
import gzip
import itertools as it
import json
from pathlib import Path

here=Path(__file__).resolve().parent
roots={n:set(map(tuple,E)) for n,E in json.loads((here/'roots.json').read_text()).items()}
assert set(roots)=={'root-00','root-01'}
assert all(len(E)==99 and all(0<=u<v<21 for u,v in E) for E in roots.values())
C=collections.Counter()
seen=set()
for d in json.loads(gzip.decompress((here/'cliques.json.gz').read_bytes())):
    r=d['root'];E=roots[r];A={tuple(e) for e in d['removed']};B={tuple(e) for e in d['added']}
    assert len(A)==len(B)==3 and A<=E and not B&E and all(0<=u<v<21 for u,v in B)
    key=(r,tuple(sorted(A)),tuple(sorted(B)))
    assert key not in seen
    seen.add(key)
    H=(E-A)|B
    S=sorted(d['old_clique'])
    assert len(S)==len(set(S))==8 and all(0<=u<21 for u in S)
    assert all(e in H for e in it.combinations(S,2))
    C[r,d['prior']]+=1
assert len(seen)==269
assert C=={('root-00','geometry-open'):22,('root-00','K9'):18,('root-00','alias'):9,('root-01','geometry-open'):116,('root-01','alias'):70,('root-01','separator-cycle'):34}
print('found literal coned K9 in all',len(seen),'labelled repairs',dict(C))
