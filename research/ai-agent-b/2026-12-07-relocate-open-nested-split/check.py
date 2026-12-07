"""Verify a physical split relocation without deleting any target edges."""
import collections
import gzip
import json
import runpy
from pathlib import Path
p=Path(__file__).resolve().parent
r=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[r[v]for v in ('uv','edges','rotation','colour')]
old=p.parent/'2026-12-07-spare-capacity-nesting'
runpy.run_path(str(old/'check.py'))
source=next(x['target']for x in json.loads(gzip.decompress((old/'controls.json.gz').read_bytes()))if x['target']['n']==49)
z=json.loads((p/'control.json').read_text());q=z['target'];n,N=z['n'],q['n'];F=edges(q['edges'],N)
assert F==edges(source['edges'],N)
M=z['previous_map'];m=z['previous_n'];A=[edges(W,m)for W in z['previous_pages']];assert not A[0]&A[1]
assert len(M)==m and set(M)==set(range(N)) and {edge(M[u],M[v])for u,v in A[0]|A[1]}==F
for W in A:rotation(m,W)
G=collections.Counter(M);J=[]
for u,v in z['folds']:
    assert 0<=u<v<m and M[u]==M[v]
    J.append(M[u]);G[M[u]]-=1
x=z['new_target_copy'];assert len(J)==len(set(J))==2 and x not in J and n==m-1
G[x]+=1;M=z['quotient_map'];assert collections.Counter(M)==G and len(M)==n
P=[edges(z[f'edges_part{j}'],n)for j in (1,2)];assert not P[0]&P[1]
for W in P:rotation(n,W)
E=P[0]|P[1];assert {edge(M[u],M[v])for u,v in E}==F and len(E)==len(F)
colour(z['colouring9'],n,9,E);colour(q['colouring10'],N,10,F)
print('Verified',m,'→',n,'physical labels, pages',list(map(len,P)),'and unchanged exact-ten',N,len(F))
