"""Check the exact remaining three seams on the nonclique regulator ring."""
import collections
import json
import runpy
from pathlib import Path
p=Path(__file__).resolve().parent
b=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[b[k]for k in ('uv','edges','rotation','colour')]
a=json.loads((p.parent/'2026-12-07-odd-two-spare-demand'/'actual-odd-spare-ring-3-9.json').read_text())
z=json.loads((p/'control.json').read_text());q=z['target'];n,N=z['n'],q['n'];F=edges(q['edges'],N)
assert F==edges(a['target']['edges'],N)and q['outputs']==a['target']['outputs']
m=z['previous_n'];C=z['previous_map'];A=[edges(W,m)for W in z['previous_pages']]
assert m==n+1 and len(C)==m and not A[0]&A[1]and {edge(C[u],C[v])for u,v in A[0]|A[1]}==F
for W in A:rotation(m,W)
L=z['folds'];assert len(L)==1 and z['new_target_copy'] is None
u,v=L[0];assert 0<=u<v<m and C[u]==C[v]
P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
for W in P:rotation(n,W)
E=P[0]|P[1];M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))and {edge(M[u],M[v])for u,v in E}==F
K=collections.Counter(C);K[C[u]]-=1;assert collections.Counter(M)==K
extra={u for u,d in K.items()if d>1}
assert extra=={2,3,31} and set(q['outputs'])&extra=={31} and all(K[u]==2 for u in extra)
colour(z['colouring9'],n,9,E);colour(q['colouring10'],N,10,F)
print('Verified',n,len(E),list(map(len,P)),'→',N,len(F),'with remaining copies',sorted(extra))
