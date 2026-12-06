from importlib.util import spec_from_file_location,module_from_spec
from itertools import combinations
from pathlib import Path
import json
p=Path(__file__).resolve().parent
m=spec_from_file_location('rotation',p.parent/'2026-12-06-compact-nine-colour-control'/'check.py')
h=module_from_spec(m);m.loader.exec_module(h)
z=json.loads((p/'control.json').read_text());n=z['n'];assert n==11
P=[{tuple(e) for e in z[f'edges_part{i}']} for i in (1,2)]
E=P[0]|P[1];assert len(E)==50 and not P[0]&P[1]
assert E=={(u,v) for u,v in combinations(range(n),2) if (u<5<=v) or (u>=5) or v-u in (1,4)}
for E0,R in zip(P,z['rotations']):h.page(n,E0,R)
c=z['colouring9'];assert len(c)==n and set(c)==set(range(9)) and all(c[u]!=c[v] for u,v in E)
print('Verified K6 join C5 in two spherical rotations:',list(map(len,P)))
