"""Stronger criterion: require each selected old site to be the sole
occupant of hue eight in the *whole* graph, including receivers."""
import json
from pathlib import Path
here=Path(__file__).parent
read=lambda f:json.loads((here/f).read_text())
G=read('singleton-regeneration.json')['control'];W=read('whole-graph-singletons.json')
assert len(W)==37
for v,s in enumerate(W):
    w=list(map(int,s))
    assert len(w)==G['n']==39 and set(w)==set(range(9))
    assert [a for a,c in enumerate(w)if c==8]==[v]
    assert all(w[a]!=w[b]for a,b in G['edges'])
print('All 37 old sites can individually be the only vertex of hue eight anywhere in the full graph.')
