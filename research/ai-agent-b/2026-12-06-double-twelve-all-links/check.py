"""Check the six explicit palettes and the rim-pair property used in the proof."""
import itertools,json
from pathlib import Path
p=Path(__file__).resolve().parent.parent
z=json.loads((p/'2026-12-06-compact-nine-colour-control'/'control.json').read_text())
E={tuple(e) for j in (1,2) for e in z[f'edges_part{j}']};assert z['n']==12 and len(E)==59
P=[]
for i in range(5):
    c=[None]*12;c[i]=0
    for j in range(1,5):c[(i+j)%5]=1+(j-1)%2
    for j in range(5,11):c[j]=j-2
    c[11]=c[10];P.append(c)
c=P[0].copy();c[10]=c[0];P.append(c)
assert all(len(set(c))==9 and all(c[u]!=c[v] for u,v in E) for c in P)
C={tuple(sorted((u,v))) for c in P[:5] for u,v in itertools.combinations(range(5),2) if c[u]==c[v]}
assert len(C)==5
assert all(not all(tuple(sorted(e)) in C for e in itertools.combinations(S,2)) for S in itertools.combinations(range(5),3))
assert 6*24-12-2*len(E)==14 and 6*13-12-len(E)==7
assert min(s*(10-s) for s in range(2,9))==16
print('Six proper palettes, five rim nonedges, and both cross-edge capacity bounds verified.')
