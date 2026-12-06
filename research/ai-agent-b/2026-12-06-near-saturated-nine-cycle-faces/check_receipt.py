"""Check that the one-unit-slack reference domain was fully traversed."""
import collections,gzip,json,sys
from pathlib import Path
from saturated_cycle_face_triangles import orbit_words
z=json.loads(gzip.decompress(Path(sys.argv[1]).read_bytes()))
R=json.loads(Path(sys.argv[2]).read_text());W=collections.defaultdict(set)
for q in orbit_words(9):W[q.count(0)].add(q)
seen=collections.defaultdict(set)
for r in R['rows']:
    k=r['id'],r['edge_count'];a=tuple(r['pattern'])
    assert r['state']=='closed' and a not in seen[k]
    seen[k].add(a)
expect=set()
for q in z['rotations']:
    H=[sorted((len(F)-3 for F in L),reverse=True) for L in q['faces']]
    for e in range(1,9):
        if sum(H[0][9-e:])+sum(H[1][e:])==4:
            assert H[0][8-e]>0 and H[1][e-1]>0
            expect.add((q['id'],e))
assert set(seen)==expect and all(seen[i,e]==W[e] for i,e in expect)
assert len(seen)==40 and sum(map(len,seen.values()))==343
print('40 one-unit-slack edge-count scopes; all 343 page patterns')
