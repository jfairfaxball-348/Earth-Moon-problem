"""Replay actual three-donor layers and the row-edge ablation colourings."""
import itertools as it
import json
import runpy
from pathlib import Path
p=Path(__file__).resolve().parent
tool=runpy.run_path(str(p.parent/'2026-12-07-residual-hue-rings'/'check.py'))
z=json.loads((p/'control.json').read_text());tool['verify_ring'](z)
T=z['target'];n=T['n'];E={tuple(e)for e in T['edges']};F={tuple(sorted((u,v)))for R in T['rows']for u,v in it.combinations(R,2)}
a=json.loads((p/'row-ablations.json').read_text())
assert {tuple(w['removed'])for w in a}==F
for q in a:
    e=tuple(q['removed']);c=q['colouring9'];tool['colour'](c,n,9,E-{e})
    assert c[0]==c[3]==c[e[0]]==c[e[1]]
print('Verified all six row-edge ablation colourings.')
