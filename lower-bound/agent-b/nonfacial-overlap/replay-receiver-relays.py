"""Verify both native splits, every bridge/triangle ablation and all port modes."""
import json,runpy
from itertools import combinations,product
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
U=P.parent/'facial-port-completion'
if not U.is_dir():U=P.parent/'B0640-publish'
check=runpy.run_path(str(U/'replay-native-ports.py'))['check']
projection=runpy.run_path(str(U/'replay-endpoint-menu.py'))['projections']
base=P/'overlap-283.json'
if not base.is_file():base=P.parent/'B0740-overlap-5.json'
B=json.loads(base.read_text()); P0,_=check(B); E=set.union(*P0)
Q=B['overlap']; N=B['n']
for file,k,palette,m in [('overlap-bridge-300',2,{0},300),('overlap-triangle-307',3,{0,1},307)]:
    J=json.loads((P/(file+'.json')).read_text())
    pages,_=check(J); S=set.union(*pages)
    assert all(a<=b for a,b in zip(P0,pages)) and len(S)==m and J['n']==N+k
    assert {e for e in S if max(e)<N}==E
    assert max(map(len,nx.find_cliques(nx.Graph(S))))<=7
    old=J['blocked_word']; assert len(old)==N and all(0<=c<9 for c in old)
    assert all(old[u]!=old[v] for u,v in E)
    recv=range(N,N+k); K=set(combinations(recv,2))
    assert K<pages[0] and {e for e in S if min(e)>=N}==K
    for u in recv:
        guards={a for a,b in S if b==u and a<N}
        assert len(guards)==9-len(palette)
        assert set(range(9))-{old[a]for a in guards}==palette
    def grows(T):
        return [old+list(w) for w in product(sorted(palette),repeat=k)
                if all(w[u-N]!=w[v-N] for u,v in T)]
    assert not grows(K)
    for e in K:
        words=grows(K-{e});assert words
        assert all(any(w[u]==w[v]for u,v in K) and all(w[u]!=w[v]for u,v in S-{e})for w in words)
    modes=lambda n,E:set(projection(set(range(n)),sorted(E),Q[:1],[0],Q))
    assert tuple(Q)==tuple(J['ports'])
    assert modes(J['n'],S)==modes(N,E)==set(map(tuple,J['live']))
    print(file,J['n'],len(S),list(map(len,pages)),len(K),'essential link(s); ten port patterns survive')
