"""Replay the rank-six palette, mixed donor coverage, and literal planar tetrahedron."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
P=Path(__file__).resolve().parent
h=runpy.run_path(str(P.parent/'2026-12-07-use-the-roomier-body-on-the-fork-and-isolate-the-probe'/'check.py'))
u,donor=h['u'],h['donor'];e,es,cl,join=map(u.get,('edge','es','cli','join_pentagon'))
def check(z,pairs):
    q=z['target'];E=es(q['edges']);R=set(q['right']);ps=q['probes']
    assert R==set(range(9)) and len(set(ps))==len(ps)==4 and R.isdisjoint(ps)
    K={7,8};D=(cl((0,1,2,3))-{(0,3)})|(cl((0,4,5,6))-{(0,6)})|{(3,6)}
    assert {f for f in E if set(f)<=R}==D|cl(K)|{e(a,b)for a,b in it.product(range(7),K)}
    # Each diamond equates its omitted tips in three colours. The bridge contradicts their equality.
    # Joining the K2 to the whole linked pair forces six right colours.
    assert cl(ps)<=E
    for p,S,A,b,v0 in zip(ps,q['reserves'],q['maps'],q['donors'],pairs,strict=True):
        n=b['n'];F=es(b['edges']);H={f for f in F if max(f)<n-1}
        if v0 is None:
            assert n==12;join(H,range(11),6)
        else:
            assert n==22 and F==donor(*v0)[0] and len(H)==99
        assert len(A)==len(set(A))==n and A[-1]==p and set(S)=={A[v]for v in b['omit']}
        assert F==H|{e(v,n-1)for v in set(range(n-1))-set(b['omit'])}
        assert {e(A[v],A[w])for v,w in F}<=E
        assert all(e(p,r)in E or all(e(s,r)in E for s in S)for r in R)
    # Equality to any right colour would remove it from all positions of one nine-colour donor.
    # The literal clique of four probes cannot use the at most three remaining hues.
    u['colour'](q['n'],E,q['colouring10'],10)
    J,W,Y=u['draw'](z,E);assert all(J.count(v)==1 for v in ps)
    tetra=cl(J.index(v)for v in ps)
    assert any(tetra<=A for A in W)
    print('roomy tetrahedron',q['n'],len(E),len(J),list(map(len,W)))
    return q,E,J,W,tetra
if __name__=='__main__':
    data=json.loads(gzip.decompress(base64.b64decode((P/'mixed-roomy-tetrahedron.json.gz.b64').read_text())))
    for z,t in data:check(z,t)
