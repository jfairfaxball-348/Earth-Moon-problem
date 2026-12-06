import json
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
p=Path(__file__).resolve().parent
f=spec_from_file_location('rotation',p.parent/'2026-12-06-compact-nine-colour-control'/'check.py')
m=module_from_spec(f);f.loader.exec_module(m)
z=json.loads((p/'control.json').read_text())
q=json.loads((p.parent/'2026-12-06-eleven-label-nine-critical-control'/'control.json').read_text())
P=[{tuple(e) for e in z[f'edges_part{k}']} for k in (1,2)]
old={tuple(e) for k in (1,2) for e in q[f'edges_part{k}']}
assert z['n']==22 and [len(U) for U in P]==[60,60] and not P[0]&P[1]
E=P[0]|P[1];assert old=={(u,v) for u,v in E if v<11}
for U,R in zip(P,z['rotations']):m.page(22,U,R)
c=z['colouring9'];assert len(c)==22 and all(c[u]!=c[v] for u,v in E)
d=[sum(u in e for e in E) for u in range(22)];assert d==z["degree"]; L=set(range(22))
while True:
    K={u for u in L if sum(u in e and set(e)<=L for e in E)<9}
    if not K:break
    L-=K
assert len(L)==z["nine_core"]==21
print('Verified literal 22-label, 120-edge, nine-colourable control with a 21-label 9-core.')
