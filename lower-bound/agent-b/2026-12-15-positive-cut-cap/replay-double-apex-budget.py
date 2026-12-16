"""Check the native quotient and the literal two-edge seven-colour cover."""
from pathlib import Path
from itertools import combinations
from runpy import run_path
from contextlib import redirect_stdout
import io
ROOT=Path(__file__).resolve().parent
with redirect_stdout(io.StringIO()):
    V=run_path(str(ROOT/'replay-positive-transfer.py'))
load, verify, mapped, pairs = (V[z] for z in ('load','verify','mapped','pairs'))
A=load(ROOT/'two-demand-positive-transfer.json')
Ea,Pa=verify(A,(21,99),[50,49])
D=load(ROOT/'double-apex-control.json')
E,P=verify(D,(19,99),[50,49])
m=dict(D['map_hub'])
assert m=={**{u:u for u in range(19)},18:17,19:18,20:18}
assert P==[mapped(p,m)for p in Pa]
for p in Pa:
    used={u for e in p for u in e}
    assert len(used&{17,18})==len(used&{19,20})==1
old=pairs(e for e in E if e[1]<17)
assert E==old|{(u,a)for u in range(17)for a in (17,18)}
options=sorted(set(combinations(range(17),2))-old)
covers=[]
for w in load(ROOT/'double-apex-seven-words.json'):
    assert len(w)==17 and all(0<=c<7 for c in w)
    assert all(w[u]!=w[v]for u,v in old)
    covers.append({e for e in options if w[e[0]]!=w[e[1]]})
checked=0
for k in range(3):
    for t in combinations(options,k):
        assert any(set(t)<=c for c in covers),t
        checked+=1
assert len(options)==71 and checked==2557
print('19/99 quotient, 2557 additions of at most two old edges covered by literal seven-words')
