"""Verify the four true private corners, four literal collar sums and all actual edges."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
h=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))
u,donor,e,es,cl,join=map(h.get,('u','donor','e','es','cl','join'))
for z,templates in json.loads(gzip.decompress(base64.b64decode((P/'rim-first-native-collars.json.gz.b64').read_text()))):
    q=z['target'];E=es(q['edges']);p=q['probes'];r=q['actual_private_corners'];R=set(q['right']);L=q['maps'];k=q['upper_sheet']
    assert R==set(range(9)) and k in (0,1) and len(set([*p,*r]))==8 and not R.intersection([*p,*r])
    D=(cl((0,1,2,3))-{(0,3)})|(cl((0,4,5,6))-{(0,6)})|{(3,6)}
    assert {f for f in E if set(f)<=R}==D|{(7,8)}|{e(a,b)for a,b in it.product(range(7),(7,8))}
    # The linked diamonds need four colours and their joined K2 adds two.
    C=es(zip(r,r[1:]+r[:1]));S=es(zip(p,r));U=cl(p);d=e(*q['lower_probe_edge'])
    assert d in U and C==es(q['private_rim']) and S==es(q['probe_spokes'])
    W=list(map(es,q['frame_pages']));assert set.union(*W)<=E
    N=1+max(it.chain.from_iterable(set.union(*W)));u['sheets'](N,*W)
    assert (U-{d})|C|S<=W[k] and d in W[k^1]
    # This is a real diamond/rim framework, with a shared virtual seam to
    # every donor on the other page. The opposite copy is not an edge.
    ok,rot=nx.check_planarity(nx.Graph(sorted(W[k^1]|S)));assert ok;rot.check_structure()
    T=set.union(*W)
    for v,w,U0,H0,b,pp,corner in zip(p,r,L,q['reserves'],q['donors'],templates,q['corner_locals'],strict=True):
        h0=b['n'];B=es(b['edges']);A={f for f in B if max(f)<h0-1}
        if pp is None:assert h0==12;join(A,range(11),6)
        else:assert h0==22 and B==donor(*pp)[0]
        assert len(U0)==len(set(U0))==h0 and U0[-1]==v and set(H0)=={U0[j]for j in b['omit']}
        t,j=corner;assert U0[t]==w and e(t,h0-1)in B
        assert B==A|{e(j0,h0-1)for j0 in set(range(h0-1))-set(b['omit'])}
        mapped={e(U0[a],U0[b0])for a,b0 in B};assert mapped<=E;T|=mapped
        assert all(e(v,a)in E or all(e(a,b0)in E for b0 in H0)for a in R)
        assert {i for i,x in enumerate(L)if w in x}=={p.index(v)}
    assert T==E
    # Every probe avoids the six right hues in a nine-word, contradicting K4.
    u['colour'](q['n'],E,q['colouring10'],10)
    J,W,Y=u['draw'](z,E)
    assert all(J.count(v)==1 for v in [*p,*r])
    assert {e(J.index(a),J.index(b))for a,b in (U-{d})|C|S}<=W[k]
    assert e(J.index(d[0]),J.index(d[1]))in W[k^1]
    print('framework-first proper-nine drawing',q['n'],len(E),len(J),list(map(len,W)))
