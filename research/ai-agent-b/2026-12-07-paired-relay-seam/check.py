"""Check the 120-vertex multi-peer guard proof and one real cross-agent fold."""
import gzip
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx

d=Path(__file__).resolve().parent
h=runpy.run_path(str(d.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[h[k]for k in ('uv','edges','rotation','colour')]
r=json.loads(gzip.decompress((d/'relays.json.gz').read_bytes()));a=r['original'];z=r['folded']
n=a['n'];m=z['n'];assert n==139 and m==138
M=a['quotient_map'];assert len(M)==n and set(M)==set(range(120))
A=[edges(Q,n)for Q in a['pages']];assert not A[0]&A[1]
for W in A:rotation(n,W)
E=A[0]|A[1];colour([int(c)for c in a['colour9']],n,9,E)
F={edge(M[u],M[v])for u,v in E};assert F==edges(z['target']['edges'],120)
assert len(F)==675 and max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))==8
colour([int(c)for c in a['quotient_ten']],120,10,F)
assert {e for e in F if e[1]<10}==set(it.combinations(range(10),2))-set(it.combinations(range(5),2))
guards={}
for u,v,x,k in a['guards']:
    D=set(range(10+11*k,21+11*k))
    G=nx.Graph([(i,j)for i,j in F if {i,j}<=D]);U={i for i in G if G.degree(i)==10};C=G.subgraph(D-U)
    assert len(U)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
    assert {i for i in D if edge(u,i)not in F and edge(v,i)not in F}=={x}
    guards[u,v]=x
for i,j in it.combinations(range(5),2):
    assert edge(guards[i,j],guards[j,i]) in F
# Ten missing centre pairs differ because each would place a common hue
# on two adjacent hidden guards, one from each chosen donor.
u,v=z['actual_ghost_seams'][0];assert 0<=u<v<n and M[u]==M[v] and (u,v)not in E
P=[edges(W,n)for W in z['parent_new_pages']];assert not P[0]&P[1] and P[0]|P[1]==E
assert set(map(tuple,z['reassigned_edges']))==A[0]^P[0]
for W in P:rotation(n,W|{(u,v)})
J=[i-int(i>v)for i in range(n)];J[v]=J[u]
assert all(M[i]==z['quotient_map'][J[i]]for i in range(n))
Y=[{edge(J[x],J[y])for x,y in W}for W in P]
Q=[edges(z[f'edges_part{j}'],m)for j in (1,2)]
assert not Q[0]&Q[1]and Q[0]<=Y[0] and Q[1]<=Y[1] and Q[0]|Q[1]==Y[0]|Y[1]
for W in Q:rotation(m,W)
M=z['quotient_map'];assert {edge(M[x],M[y])for x,y in Q[0]|Q[1]}==F
colour(z['colouring9'],m,9,Q[0]|Q[1])
print('Verified one real seam folded in Agent A’s 139-vertex scale-up:',m,len(F),list(map(len,Q)))
