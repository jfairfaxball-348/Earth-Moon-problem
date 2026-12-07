"""Check the original 76-vertex colour argument, the clique-guard quotient, and the 81-label drawing."""
from pathlib import Path
import base64,gzip,json,itertools as it,runpy
P=Path(__file__).resolve().parent
u=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))['u']
e,es,cl,join=map(u.get,('edge','es','cli','join_pentagon'))
for z in json.loads(gzip.decompress(base64.b64decode((P/'literal-shared-clique-guard.json.gz.b64').read_text()))):
    q=z['target'];A=q['parent'];E0=es(A['edges']);E=es(q['edges']);C={e(v,(v+1)%5)for v in range(5)}
    K=C|{e(v,5+w)for f in C for v,w in (f,f[::-1])}|{(v,10)for v in range(5,10)}
    R0=K|{(11,12)}|es(it.product(range(11),(11,12)))
    R=set(A['right']);ps=set(A['probes']);Z=A['right_source']
    assert set(Z)==R and all(Z[v]!=Z[w]for v,w in R0)
    assert {e(Z[v],Z[w])for v,w in R0}=={f for f in E0 if set(f)<=R} and cl(ps)<=E0
    # The Mycielski pentagon forces four; its joined edge makes six.
    cover=set();all_bodies=set();body=None
    x,y=q['genuinely_merged'];H=set(q['old_body'])
    for row in A['modules']:
        D={v for i,v in row['short_map'].items()if int(i)<11};assert len(D)==11 and not D&(ps|R|all_bodies);all_bodies|=D
        U={f for f in E0 if set(f)<=D};join(U,D,6)
        for p in row['probes']:
            r=row['right'];assert p in ps and r in R and all(e(p,v)in E0 or e(r,v)in E0 for v in D)
            cover.add((p,r))
        if D==H:
            assert y in D and all(e(y,v)in E0 for v in D-{y})
            assert all(e(x,p)in E0 and e(y,p)in E0 for p in row['probes'])
            join({f for f in U if y not in f},D-{y},5);body=D
    assert x in R and body==H and y not in R|ps and cover=={(p,r)for p,r in it.product(ps,R)if e(p,r)not in E0}
    # Every probe avoids the six right hues in nine; their actual K4 needs four.
    u['colour'](A['n'],E0,A['colouring10'],10)
    M=q['homomorphism'];assert len(M)==A['n'] and M[x]==M[y] and len(set(M))==q['n']==A['n']-1
    assert all(M[v]!=M[w]for v,w in E0) and E=={e(M[v],M[w])for v,w in E0}
    u['colour'](q['n'],E,q['colouring10'],10)
    J,W,_=u['draw'](z,E);w=J.index(M[x]);assert J.count(M[x])==1 and w==q['physical_guard']
    assert all(J.count(M[p])==1 for p in ps)
    assert all(any(e(w,J.index(M[v]))in X for X in W)for v in body-{y})
    assert any(e(w,J.index(M[r]))in set.union(*W) for r in R-{x} if e(x,r)in E0)
    print('one actual clique guard from A’s compact four-probe case',q['n'],len(E),len(J),list(map(len,W)),x,y)
