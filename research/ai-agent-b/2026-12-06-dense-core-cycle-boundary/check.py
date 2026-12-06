"""Recheck the candidate's exact chromatic number and literal dense-core boundary."""
import importlib.util,itertools,json
from pathlib import Path
p=Path(__file__).resolve().parent;base=p.parent
spec=importlib.util.spec_from_file_location('palettes',base/'2026-12-06-double-compact-annular'/'check.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
q=json.loads((p/'candidate.json').read_text());n=q['n'];E={tuple(e) for e in q['edges']}
assert n==23 and len(E)==126 and all(0<=u<v<n for u,v in E)
def old(dir):
    z=json.loads((base/dir/'control.json').read_text());return {tuple(e) for j in (1,2) for e in z[f'edges_part{j}']}
L=old('2026-12-06-eleven-label-nine-critical-control')
R=old('2026-12-06-compact-nine-colour-control')
assert L=={e for e in E if e[1]<11}
assert R=={(u-11,v-11) for u,v in E if u>=11}
Y={e for e in E if e[0]<11<=e[1]};assert len(Y)==17
def extends(P,Q):
    A=[511]*9
    for u,v in Y:A[P[u]]&=~(1<<Q[v-11])
    S={0}
    for L in A:S={m|1<<j for j in range(9) if L>>j&1 for m in S if not(m>>j&1)}
    return 511 in S
P=mod.colours(11,L);Q=mod.colours(12,R);assert (len(P),len(Q))==(5,6)
assert not any(extends(x,y) for x,y in itertools.product(P,Q))
c=q['colouring10'];assert len(c)==n and set(c)==set(range(10)) and all(c[u]!=c[v] for u,v in E)
S=set(q['core']);C={e for e in E if set(e)<=S}
B={u for u in S if any(tuple(sorted((u,v))) in E for v in set(range(n))-S)}
A={e for e in E if set(e)<=B}
assert len(C)==58 and len(S)==12 and len(C)>4*len(S)-7
assert B=={0,1,2,3,21} and A=={(0,1),(1,2),(1,21),(2,3)}
assert 6*n-12-len(E)==0
print('Thirty incompatible palette pairs, a proper ten-colouring, and a tree boundary on the dense 12-label core verified.')
