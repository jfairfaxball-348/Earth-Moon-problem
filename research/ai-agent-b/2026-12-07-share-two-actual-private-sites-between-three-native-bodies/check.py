"""Replay the induced colour obstruction and the two genuine, disjoint overlaps."""
import base64,gzip,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
u=runpy.run_path(str(P.parent/'2026-12-07-spread-the-missing-right-hues-and-use-a-roomier-third-bank'/'check.py'))
e,es=u['e'],u['es']
D=json.loads(gzip.decompress(base64.b64decode((P/'two-shared-sites.json.gz.b64').read_text())))
for z,parent,templates in D:
    E=u['lower_fork'](parent,templates);q=z['target'];Y=es(q['edges']);M=q['homomorphism']
    assert len(M)==parent['n'] and set(M)==set(range(q['n'])) and all(M[a]!=M[b]for a,b in E)
    assert Y=={e(M[a],M[b])for a,b in E}
    assert len(q['shared_pairs'])==len(q['shared'])==2 and len(set(q['shared']))==2
    for (a,b),v in zip(q['shared_pairs'],q['shared'],strict=True):
        assert {j for j,x in enumerate(M)if x==v}=={a,b}
    J,W,F=u['u']['draw'](z,Y);u['u']['colour'](q['n'],Y,q['colouring10'],10)
    G=nx.Graph(F);maps=parent['maps'];p=parent['probes'];c=q['central_body']
    for i,(a,b) in enumerate(q['shared_pairs']):
        j=q['other_bodies'][i];s=M[a];assert s==M[b] and J.count(s)==1
        assert a in maps[c] and b in maps[j] and e(p[c],a)in E and e(p[j],b)in E
        v=z['actual_shared_private'][i];assert J[v]==s
        for row in (c,j):
            private={M[u]for u in maps[row] if u not in p and M[u] not in q['shared']}
            assert any(J[w]in private for w in G[v])
    assert z['actual_probes']==[M[v]for v in p if J.count(M[v])==1]
    print('two real different shared donor corners',q['n'],len(Y),len(J),list(map(len,W)),z['actual_probes'])
