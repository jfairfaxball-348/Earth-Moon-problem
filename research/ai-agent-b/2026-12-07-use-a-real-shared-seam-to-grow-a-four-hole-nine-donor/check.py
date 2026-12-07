"""Verify that a larger four-hole row retains a real 9-chromatic Hajós body."""
import base64,gzip,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
a=runpy.run_path(str(P/'palette.py'));e,es,join,sheets,colour=map(a.get,('edge','es','join_pentagon','sheets','colour'))
X=json.loads(gzip.decompress(base64.b64decode((P/'roomier-native.json.gz.b64').read_text())))
for z,charts in X['roomier']:
    p=z['probe'];W=list(map(es,z['pages']));E=es(z['edges'])
    assert p==21 and z['n']==22 and len(E)==116 and E==set.union(*W)
    actual=[];bridge=[];glue=[];Common=[];all_edges=[]
    for h,d,M in zip(charts,z['deleted_edges_local'],z['maps'],strict=True):
        assert len(M)==len(set(M))==12 and M[0]==p
        V=set.union(*map(es,h['pages']))
        join(V,range(1,12),6)
        src={f for f in V if min(f)>0};G=nx.Graph(src)
        g=h['real_edge'][1];assert d[0]==g and all(G.degree[u]==10 for u in d)
        assert e(*d) in src
        actual.append({e(M[u],M[v])for u,v in src-{e(*d)}})
        all_edges.append({e(M[u],M[v])for u,v in V-{e(*d)}})
        glue.append(M[g]);bridge.append(M[d[1]]);Common.append(set(M))
        edge=e(0,g);k=h['real_sheet']
        H=es(h['pages'][k^1])|{edge};ok,R=nx.check_planarity(nx.Graph(sorted(H)));assert ok;R.check_structure()
    assert glue[0]==glue[1] and Common[0]&Common[1]=={p,glue[0]}
    assert e(*bridge)==tuple(z['bridge'])
    assert E==set.union(*all_edges)|{e(*bridge)}
    Q={f for f in E if p not in f}
    assert Q==set.union(*actual)|{e(*bridge)}
    assert not any(len(C)>=8 for C in nx.find_cliques(nx.Graph(Q)))
    # In an eight-word each deleted Q-edge must have equal endpoint hues.
    # Both deleted edges meet the gluing vertex, so the bridge contradicts that.
    assert len(z['omit'])==4 and {u for u in range(p) if e(p,u)not in E}==set(z['omit'])
    sheets(22,*W);colour(22,E,z['colouring9'],9)
    print('native exact-nine four-hole row',len(Q),len(E),list(map(len,W)))
for z in X['five']:
    a['direct'](z)
    assert len(z['target']['coverage_preserving_surgery'])>=8
