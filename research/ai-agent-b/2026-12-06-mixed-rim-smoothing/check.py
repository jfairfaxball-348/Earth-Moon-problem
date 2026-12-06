"""Literal replay of the four mixed-donor chromatic leads."""
import importlib.util,itertools,json
from pathlib import Path
p=Path(__file__).resolve().parent;base=p.parent
f=importlib.util.spec_from_file_location('palettes',base/'2026-12-06-double-compact-annular'/'check.py')
m=importlib.util.module_from_spec(f);f.loader.exec_module(m)
def get(d):
    q=json.loads((base/d/'control.json').read_text())
    return {tuple(e)for j in (1,2)for e in q[f'edges_part{j}']}
L=get('2026-12-06-eleven-label-nine-critical-control');R=get('2026-12-06-compact-nine-colour-control')
P=m.colours(11,L);Q=m.colours(12,R)
def extends(Y,p,q):
    A=[511]*9
    for u,v in Y:A[p[u]]&=~(1<<q[v-11])
    S={0}
    for w in A:S={m|1<<i for i in range(9) if w>>i&1 for m in S if not(m>>i&1)}
    return 511 in S
z=json.loads((p/'leads.json').read_text());assert len(z)==4 and (len(P),len(Q))==(5,6)
for t in z:
    E={tuple(e)for e in t['edges']};assert t['n']==23 and len(E) in (124,125)
    assert L=={e for e in E if e[1]<11} and R=={(u-11,v-11)for u,v in E if u>=11}
    C=t['colouring10'];assert len(C)==23 and set(C)==set(range(10)) and all(C[u]!=C[v] for u,v in E)
    Y={e for e in E if e[0]<11<=e[1]}
    assert not any(extends(Y,p,q)for p,q in itertools.product(P,Q))
    assert {u for u,v in Y if u<5}==set(range(5))
print('Checked four labelled exact-ten graphs and their five-rim contact obstruction.')
