from pathlib import Path
import collections
import json
import runpy

P=Path(__file__).resolve().parent
check=runpy.run_path(str(P.parent/'2026-12-07-two-owners-in-each-window'/'check.py'))['check']
for f in sorted(P.glob('control-*.json')):
    check(f)
    z=json.loads(f.read_text())
    q=z['target']
    c=collections.Counter(z['quotient_map'])
    assert all(c[u]==1 for u in q['donor'])
    assert len([u for u in q['centres']if c[u]>1])==3
    assert all(c[v]==1 for v in c if v not in set(q['centres']+q['regulators']))
    print('Remaining appearances:',sorted((v,n)for v,n in c.items()if n>1))
