"""Check rank-nine donors, nonfacial ownership and exact named menus."""
import json
from pathlib import Path
import runpy
import networkx as nx
P=Path(__file__).resolve().parent
U=P.parent/'facial-port-completion'
if not U.is_dir():U=P.parent/'B0640-publish'
Y=runpy.run_path(str(U/'replay-native-ports.py'))
Z=runpy.run_path(str(U/'replay-endpoint-menu.py'))
D=P.parent/'2026-12-15-sparse-dual-receivers'/'sparse134-donor.json'
if not D.is_file():D=P.parent/'sparse134-donor.json'
F=set(map(tuple,json.loads(D.read_text())['edges']))
read=lambda s:json.loads((P/(s+'.json')).read_text())
base=read('overlap-283')
Q=base['overlap']; assert Q==[11,15,17,20,21]
M=base['second_map'];assert len(M)==len(set(M))==29 and set(range(29))&set(M)==set(Q)
edge=lambda a,b:tuple(sorted((a,b)))
E=set(map(tuple,base['edges'])); assert F<=E and {edge(M[u],M[v]) for u,v in F}<=E
assert base['n']==53 and len(E)==283
V=[set(range(29)),set(M)]
S0=[set(map(tuple,p)) for p in base['pages']]
for i,j in [(0,0),(1,1)]:
    H=nx.Graph(e for e in S0[j] if set(e)<=V[i]);H.add_nodes_from(V[i])
    assert nx.check_planarity(H)[0]
    H.add_edges_from((53,u) for u in Q)
    assert not nx.check_planarity(H)[0]
def rgs(m,word=()):
    if len(word)==m:yield word;return
    for c in range(max(word,default=-1)+2):yield from rgs(m,word+(c,))
def exact(V,E):
    return set(Z['projections'](V,sorted(E),Q[:1],[0],Q))
assert all(exact(W,{e for e in E if set(e)<=W})==exact(set(range(53)),E) for W in V)
for s,m,k,port in [('overlap-283',283,10,0),('overlap-299-port-chords',299,4,2),('overlap-299-private-chords',299,10,0)]:
    g=read(s);P0,_=Y['check'](g);J=set.union(*P0)
    assert len(J)==m and g['n']==53 and all(old<=new for old,new in zip(S0,P0))
    assert max(map(len,nx.find_cliques(nx.Graph(J))))<=7
    assert len({e for e in J-E if set(e)<=set(Q)})==port
    idx={u:i for i,u in enumerate(Q)}
    legal={p for p in rgs(5) if all(p[idx[u]]!=p[idx[v]] for u,v in J if u in idx and v in idx)}
    live=exact(set(range(53)),J)
    assert live==legal and len(live)==k
    if 'remaining_modes' in g:assert live==set(map(tuple,g['remaining_modes']))
    print(s,53,m,[len(x) for x in P0],k,'proper overlap patterns all extend')
