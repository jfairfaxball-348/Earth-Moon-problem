import collections
import json
import runpy
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
b=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[b[k]for k in ('uv','edges','rotation','colour')]
z=json.loads((p/'control.json').read_text());q=z['target'];n=z['n'];N=q['n']
old=json.loads((p.parent/'2026-12-07-thinned-colour-cores'/'core-31.json').read_text())
F=edges(q['edges'],N);assert F==edges(old['target']['edges'],N)
m=z['previous_n'];M=z['previous_map'];A=[edges(W,m)for W in z['previous_pages']]
assert not A[0]&A[1] and {edge(M[u],M[v])for u,v in A[0]|A[1]}==F
for W in A:rotation(m,W)
K=collections.Counter(M);L=z['folds']
assert len(L)==2 and all(M[u]==M[v]for u,v in L)
for u,v in L:K[M[u]]-=1
K[z['new_target_copy']]+=1
J=z['quotient_map'];assert m==n+1 and collections.Counter(J)==K and {u for u,d in K.items()if d>1}=={18,29}
P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
for W in P:rotation(n,W)
E=P[0]|P[1];assert len(E)==len(F)and {edge(J[u],J[v])for u,v in E}==F
colour(z['colouring9'],n,9,E);colour(q['colouring10'],N,10,F)
assert max(map(len,nx.find_cliques(nx.complement(nx.Graph(sorted(F))))))==5
print('Verified',n,len(E),list(map(len,P)),'with two remaining copy pairs and unchanged exact-ten target.')
