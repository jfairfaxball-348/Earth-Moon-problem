"""Replay the private quotients, actual comparison, and complete port colour spectra."""
from contextlib import redirect_stdout
from pathlib import Path
from runpy import run_path
import io
import networkx as nx

root = Path(__file__).resolve().parent
with redirect_stdout(io.StringIO()):
    eh = run_path(str(root / 'replay-positive-transfer.py'))
    sf = run_path(str(root / 'replay-cross-agent-vetoes.py'))
load, verify, pairs = (eh[k] for k in ('load', 'verify', 'pairs'))
spectrum = sf['spectrum']
def count(patterns):
    return len(patterns), sum(z[0]!=z[1] and z[2]!=z[3] and z[4]!=z[5] and z[4]!=z[6] for z in patterns)

for n, m, lenses, saved, interim, final in [
    (28, 142, (69, 73), (15,8), (15,8), (10,5)),
    (38, 201, (103, 98), (37,22), (32,22), (32,22)),
]:
    d = load(root / f'third-private-fold-{n}-{m}.json')
    E,P = verify(d, (n,m), list(lenses))
    N,M = d['source']
    old = load(root / f'two-private-folds-{N}-{M}.json')
    a,b = d['fold']
    assert b not in old['ports'] or a not in old['ports']
    image = dict(d['images'])
    preimages = [{v for v in image if image[v]==u} for u in range(n)]
    assert set(image)==set(range(N)) and set(image.values())==set(range(n))
    assert {tuple(sorted(s)) for s in preimages if len(s)>1} == {(a,b)}
    assert d['ports']==[image[u] for u in old['ports']] and len(set(d['ports']))==7
    assert (a,b) not in pairs(old['edges']) and d['transfer'] is None
    Q = [{tuple(sorted((image[v], image[w]))) for v,w in p} for p in old['pages']]
    F = set.union(*Q)
    optional = set()
    if d['spoke'] is not None:
        edge, page = d['spoke']
        optional.add(tuple(edge))
        assert tuple(edge) in P[page]
        for v, w in [edge]:
            for i,j in [(i,j) for i in preimages[v] for j in preimages[w]]:
                for p in old['pages']:
                    g = nx.Graph()
                    g.add_nodes_from(range(N))
                    g.add_edges_from(p)
                    g.add_edge(i,j)
                    assert not nx.check_planarity(g)[0]
    assert not F & optional and E==F|optional
    for j in (0,1):
        assert P[j]-optional <= Q[j]
    for n0,g,chart,expected in [(N,pairs(old['edges']),old,saved),(n,E,d,final)]:
        X = spectrum(n0,g,chart['ports'])
        assert X==set(chart['words']) and '0123456' in X and count(X)==expected
        for z,w in chart['words'].items():
            assert z==''.join(str(w[u]) for u in chart['ports'])
            assert all(w[v]!=w[w0] for v,w0 in g)
    K=nx.Graph();K.add_edges_from(E)
    assert all(len(clique)<8 for clique in nx.find_cliques(K))
    mid=count(spectrum(n,F,d['ports']))
    assert mid==interim
    print(f'{n}/{m}: {saved} → {mid} → {final} (total, dormant)')
