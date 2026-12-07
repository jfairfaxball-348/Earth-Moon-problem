"""Reconstruct the two triangle-budget obstructions and coverage-preserving direct-contact repairs."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
P=Path(__file__).resolve().parent
A=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))
u,e,es,cl=map(A.get,('u','e','es','cl'))
def book(folder,name):
    return json.loads(gzip.decompress(base64.b64decode((P.parent/folder/name).read_text())))
def bound(n,E):
    D=[set()for _ in range(n)]
    for x,y in E:D[x].add(y);D[y].add(x)
    L={(x,y):2-len(D[x]&D[y])for x,y in E if len(D[x]&D[y])<2}
    A=[set()for _ in range(n)]
    for x,y in L:A[x].add(y);A[y].add(x)
    w=sum(L.values());f=sum(k for (x,y),k in L.items()if not any(A[u]&(A[y]-{x})for u in A[x]-{y}))
    d=6*n-12-len(E)
    return w,f,w+(f+2)//3,4*d
old=book('2026-12-07-plant-the-real-private-rim-before-attaching-donors','rim-first-native-collars.json.gz.b64')
for z,_ in old:
    q=z['target'];F=es(q['edges']);assert q['n']==97 and len(F)in (566,569)
    w,f,need,cap=bound(q['n'],F);assert (w,f)==(16,8) and need==19 and cap in (4,16) and need>cap
    u['draw'](z,F);u['colour'](q['n'],F,q['colouring10'],10)
    print('original construction excluded by triangle budget',q['n'],len(F),need,cap)
# Agent C's independent frame condition for the compact 54-label case.
x,parent,_=book('2026-12-07-share-two-actual-private-sites-between-three-native-bodies','two-shared-sites.json.gz.b64')[0]
q=x['target'];D=es(q['edges']);F={g for g in D if max(g)<13};M=q['homomorphism']
assert len(F)==63>6*13-17
C={M[a[-1]]:{M[v]for v in a[:-1]}for a in parent['maps']}
bad=[(11,4),(12,1),(12,3),(12,4)];assert not set.intersection(*(set(f)for f in bad))
for a,b in bad:
    assert e(a,b)not in F and not C[a]&set(range(13))
    assert len(C[a])==11 and len({f for f in D if set(f)<=C[a]})==50
    assert all(e(a,v)in D or e(b,v)in D for v in C[a])
print('Agent C frame condition on 54/309 independently rechecked')
g=P/'direct-contact-repairs.json.gz.b64'
if g.is_file():
 for z in json.loads(gzip.decompress(base64.b64decode(g.read_text()))):
    q=z['target'];p=q['parent'];F=es(p['edges']);n=q['n'];assert any(p==a[0]['target']for a in old)
    for a,b,L in q['trades']:
        j=p['probes'].index(a);Q={e(v,b)for v in p['reserves'][j]}
        assert b in p['right'] and es(L)==Q<=F and e(a,b)not in F
        F=(F-Q)|{e(a,b)}
    assert F==es(q['edges']) and n==p['n']
    for a,H in zip(p['probes'],p['reserves'],strict=True):
        assert all(e(a,b)in F or all(e(w,b)in F for w in H)for b in p['right'])
    # Right and private donor edges are unchanged. Its six-plus-four
    # proof is constructive in the preceding native-collar checkpoint.
    w,f,need,cap=bound(n,F);assert need<=cap
    u['colour'](n,F,q['colouring10'],10)
    J,W,Y=u['draw'](z,F);probes=p['probes'];rim=p['actual_private_corners']
    assert all(J.count(v)==1 for v in probes+rim)
    k=p['upper_sheet'];d=e(*p['lower_probe_edge'])
    pinned=(cl(probes)-{d})|es(p['private_rim'])|es(p['probe_spokes'])
    assert {e(J.index(a),J.index(b))for a,b in pinned}<=W[k]
    assert e(J.index(d[0]),J.index(d[1]))in W[k^1]
    print('checked lower-density exact target and full proper-nine repair drawing',n,len(F),len(J),len(q['trades']),need,cap)
