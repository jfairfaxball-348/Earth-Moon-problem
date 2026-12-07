"""Check actual probes, native drawings and the six-plus-four colour argument."""
from pathlib import Path
import gzip,base64,json,itertools as it,runpy
P=Path(__file__).resolve().parent
u=runpy.run_path(str(P.parent/'2026-12-07-dock-the-real-probes-on-a-shared-private-triangle'/'check.py'))
e,es,cli,join=map(u.get,('edge','es','cli','join_pentagon'))
D=json.loads(gzip.decompress(base64.b64decode((P/'six-plus-four.json.gz.b64').read_text())))
for z in D:
    q=z['target'];E=es(q['edges']);R=set(q['right']);ps=q['probes']
    K={7,8};assert R==set(range(9)) and len(ps)==len(set(ps))==4 and set(ps).isdisjoint(R)
    D0=(cli((0,1,2,3))-{(0,3)})|(cli((0,4,5,6))-{(0,6)})|{(3,6)}
    assert {f for f in E if set(f)<=R}==D0|cli(K)|{e(u,v)for u,v in it.product(range(7),K)}
    # Each missing diamond edge would have same-colour tips in a three-word;
    # their shared tip and the real bridge give a contradiction. K2 adds two.
    assert cli(ps)<=E
    for p,T,A,d in zip(ps,q['reserves'],q['maps'],q['donors'],strict=True):
        F=es(d['edges']);assert d['n']==12
        join(F,range(11),6)
        assert len(A)==len(set(A))==12 and A[11]==p and set(T)=={A[v]for v in d['omit']}
        assert {e(A[u],A[v])for u,v in F}<=E
        assert all(e(p,A[u])in E for u in range(11)if u not in d['omit'])
        assert all(e(p,r)in E or all(e(v,r)in E for v in T)for r in R)
    # With nine colours every probe avoids the six right hues.
    # The actual K4 of the probes demands four outside hues, not three.
    u['colour'](q['n'],E,q['colouring10'],10)
    J,W,Y=u['draw'](z,E);assert all(J.count(v)==1 for v in ps)
    actual=cli(J.index(v)for v in ps)
    if z.get('all_tetra_edges_on_one_sheet'):assert any(actual<=S for S in W)
    print('six right colours and four actual probe colours',q['n'],len(E),len(J),list(map(len,W)))
