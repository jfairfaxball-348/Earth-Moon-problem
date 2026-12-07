"""Check the tetrahedron, actual private rim, and four probe-to-body spokes on one sheet."""
from pathlib import Path
import base64,gzip,json,runpy
P=Path(__file__).resolve().parent
h=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))
u,e,es,cl=map(h.get,('u','e','es','cl'))
D=json.loads(gzip.decompress(base64.b64decode((P/'roomy-private-rims.json.gz.b64').read_text())))
for z,source,templates in D:
    q,E,J0,W0,t0=h['check'](source,templates)
    y=z['target'];U=es(y['edges']);X=es(y['added_original'])
    assert q==y['parent'] and y['n']==q['n'] and len(X)==4 and not X&E and U==E|X
    # Adding links preserves the lower bound certified on the preceding module.
    u['colour'](y['n'],U,y['colouring10'],10)
    J,W,Y=u['draw'](z,U);assert len(J)==len(J0)
    ps=q['probes'];t=cl(J.index(v)for v in ps);assert all(J.count(v)==1 for v in ps)
    k=z['tetra_and_spokes_sheet'];assert k in (0,1) and t==es(z['actual_tetra_edges']) and t<=Y
    if z.get('actual_lower_tetra_edge') is not None:
        f=e(*z['actual_lower_tetra_edge']);assert t-{f}<=W[k] and f in W[k^1]
    else:assert t<=W[k]
    cy=z['whole_private_cycle'];assert len(cy)==len(set(cy)) and len(cy)>=4
    ring=es(zip(cy,cy[1:]+cy[:1]));assert len(ring)==len(cy) and ring<=Y
    if z.get('actual_lower_tetra_edge') is not None:assert ring<=W[k]
    else:assert ring&W[k] and ring&W[k^1]
    L=[set(A)-set([*ps,*q['right'],*sum(q['reserves'],[])])for A in q['maps']]
    assert all(any(J[v]in A for v in cy)for A in L)
    assert all(sum(J[v]in A for A in L)==1 and J.count(J[v])==1 for v in cy)
    assert len(z['private_portals'])==4
    assert {e(J[a],J[b])for i,j,p,a,b in z['private_portals']}==X
    for i,j,p,a,b in z['private_portals']:
        assert j==(i+1)%4 and p in (0,1) and J[a]in L[i] and J[b]in L[j] and e(a,b)in ring&W[p]
    spokes=es(z['actual_spokes']);assert len(spokes)==4 and spokes<=W[k]
    for i,p in enumerate(ps):
        assert any(e(J.index(p),v)in spokes for v in cy if J[v]in L[i])
    print('literal probe K4, crossing private rim and four spokes',y['n'],len(U),len(J),list(map(len,W)),len(cy))
