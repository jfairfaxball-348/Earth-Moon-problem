import itertools,json
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
p=Path(__file__).resolve().parent
f=spec_from_file_location('rotation',p.parent/'2026-12-06-compact-nine-colour-control'/'check.py')
m=module_from_spec(f);f.loader.exec_module(m)
z=json.loads((p/'control.json').read_text())
q=json.loads((p.parent/'2026-12-06-compact-nine-colour-control'/'control.json').read_text())
P=[{tuple(e) for e in z[f'edges_part{k}']} for k in (1,2)]
old={tuple(e) for k in (1,2) for e in q[f'edges_part{k}']}
assert z['n']==37 and [len(U) for U in P]==[105,105] and not P[0]&P[1]
E=P[0]|P[1];assert old=={(u,v) for u,v in E if v<12}
for U,R in zip(P,z['rotations']):m.page(37,U,R)
c=z['colouring9'];assert len(c)==37 and set(c)==set(range(9)) and all(c[u]!=c[v] for u,v in E)
q=sum(not any(e in E for e in itertools.combinations(S,2)) for S in itertools.combinations(range(37),5))
assert q==z['independent_five_count']==699
print('Verified 37 labels, 210 edges, 699 independent five-sets and a proper nine-colouring.')
