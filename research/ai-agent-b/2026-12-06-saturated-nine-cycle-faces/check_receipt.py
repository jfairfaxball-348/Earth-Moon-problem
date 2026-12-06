"""Assert the full closed saturation scope was actually traversed."""
import collections,gzip,itertools,json,sys
from pathlib import Path
from check import orbit_words
q=json.loads(gzip.decompress(Path(sys.argv[1]).read_bytes()))
z=json.loads(Path(sys.argv[2]).read_text())
W={i:{x for x in orbit_words(9) if x.count(0)==i} for i in range(10)}
R={r['id']:r for r in z['rows']};assert sorted(R)==list(range(163))
counts=collections.Counter()
for old in q['rotations']:
    D=[sorted((len(f)-3 for f in L if len(f)>3),reverse=True) for L in old['faces']]
    r=R[old['id']];P={j['e']:j for j in r['by_edge_count']}
    expect={i for i in range(10) if sum(D[0][max(1,9-i):])+sum(D[1][max(1,i):])==5}
    assert set(P)==expect
    for i,U in P.items():
        assert len(U['patterns'])==U['expected']==len(W[i])
        assert {tuple(x['pattern']) for x in U['patterns']}==W[i]
        assert all(x['state']=='closed' for x in U['patterns'])
        counts['patterns']+=len(W[i]);counts['saturated cases']+=1
assert counts=={'patterns':2256,'saturated cases':276}
print(dict(counts))
