"""Independent local proof of three essential native probe blocks."""
from itertools import combinations
from pathlib import Path
import json
from rank import rank9
from rotation_replay import verify_pages, edge

d = json.loads(Path(__file__).with_name('certificate.json').read_text())
P = verify_pages(d)
E = P[0] | P[1]
n = d['n']
old = set(range(107))
held = tuple(d['held'])
T = {tuple(f) for f in E if max(f) < 107}
assert n == 114 and len(E) == 648 and len(T) == 590
assert min(sum(v in f for f in E) for v in range(n)) >= 9
assert held in T and rank9(d['ranknine']) <= T
for k, Q in [('word9',E),('eq_word',E-{held})]:
    w=d[k]
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[a]!=w[b]for a,b in Q)
assert d['eq_word'][held[0]] == d['eq_word'][held[1]]
blocks=[set(a['block'])for a in d['irredundancy']]
assert sorted(map(len,blocks))==[2,2,3]
assert len(set.union(*blocks))==sum(map(len,blocks))==7
assert set.union(*blocks)==set(range(107,114))
assert {f for f in E if min(f)>=107}=={f for p in blocks for f in combinations(sorted(p),2)}
for a,b in zip(d['irredundancy'],blocks,strict=True):
    w = a['word']
    assert len(w)==n and set(w)<=set(range(9))
    assert all(w[u]!=w[v] for u,v in E if u not in b and v not in b)
    N=[{u for u in old if edge(u,v)in E}for v in b]
    assert all(len(s)==10-len(b)for s in N)
    palettes=[set(range(9))-{w[u]for u in s}for s in N]
    assert all(A==palettes[0]for A in palettes) and len(palettes[0])==len(b)-1
    print(f'{len(b)}-site pocket is essential even with both other pockets present')
print('114/648: both planar layers, genuine rank-nine whole core, held edge and both colour witnesses')
