"""Replay the split, the two independent rejections, and the exact port menu."""
import json,runpy
from itertools import combinations,product
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
U=P.parent/'facial-port-completion'
if not U.is_dir():U=P.parent/'B0640-publish'
check=runpy.run_path(str(U/'replay-native-ports.py'))['check']
projection=runpy.run_path(str(U/'replay-endpoint-menu.py'))['projections']
def read(name,local=None):
    f=P/(name+'.json')
    if not f.is_file():f=P.parent/(local+'.json')
    return json.loads(f.read_text())
G=read('overlap-283','B0740-overlap-5'); X=read('overlap-triangle-307','B0810-triangle')
B=read('overlap-opposed-330')
A,_=check(G);N=G['n']; Q=G['overlap']; O,_=check(X)
R,_=check(B); F=set.union(*R); old={e for e in F if max(e)<N}
assert R[0]>=O[0] and R[1]>=O[1]-{(29,40)}
assert set.union(*A)-old=={(29,40)} and old<=set.union(*A)
assert len(F)==330 and list(map(len,R))==[166,164]
assert max(map(len,nx.find_cliques(nx.Graph(F))))<=7
M=G['second_map']
D=P.parent/'2026-12-15-sparse-dual-receivers'/'sparse134-donor.json'
if not D.is_file():D=P.parent/'sparse134-donor.json'
ed=lambda u,v:tuple(sorted((u,v)))
donor=set(map(tuple,json.loads(D.read_text())['edges']))
assert donor<=old and {ed(M[u],M[v])for u,v in donor}<=old
for i,V in enumerate((set(range(29)),set(M))):
    H=nx.Graph(e for e in R[i] if set(e)<=V)
    H.add_edges_from((59,u) for u in Q)
    assert not nx.check_planarity(H)[0]
Z=(list(range(N,N+3)),list(range(N+3,N+6)))
T=[set(combinations(C,2)) for C in Z]
assert T[0]<=R[0] and T[1]<=R[1]
assert {e for e in F if min(e)>=N}==T[0]|T[1]
def guards(w,u):return {w[a]for a,b in F if b==u and a<N}
for i,w in enumerate((B['forward'],B['reverse'])):
    assert len(w)==N+3 and all(0<=c<9 for c in w)
    # Forward labels the first triangle; reverse lists the second triangle after the board.
    loc={u:(w[u] if u<N else w[N+Z[i].index(u)])for u in list(range(N))+Z[i]}
    assert all(loc[u]!=loc[v] for u,v in F if u in loc and v in loc)
    assert all(guards(w,u)==set(range(2,9))for u in Z[1-i])
    for e in T[1-i]:
        assert any(all(c[Z[1-i].index(u)]!=c[Z[1-i].index(v)]for u,v in T[1-i]-{e})
                   for c in product((0,1),repeat=3))
p=lambda n,E:set(projection(set(range(n)),sorted(E),Q[:1],[0],Q))
assert p(B['n'],F)==p(N,old)==set(map(tuple,B['live'])) and len(B['live'])==10
print('59/330: opposite-page triangles, crossed individual rejections, ten port modes.')
