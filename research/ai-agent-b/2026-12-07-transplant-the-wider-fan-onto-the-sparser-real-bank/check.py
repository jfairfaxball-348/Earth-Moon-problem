"""Replay the literal wide fan transplant and its full proper-nine drawing."""
from pathlib import Path
import base64,gzip,itertools as it,json,runpy
P=Path(__file__).resolve().parent
g=runpy.run_path(str(P.parent/'2026-12-07-mount-both-paired-fans-on-a-sparse-six-hue-Hajos-bank'/'check_palette.py'))
u=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))['u']
e,es,cl,join=map(u.get,('edge','es','cli','join_pentagon'))
for z in json.loads(gzip.decompress(base64.b64decode((P/'wide-native-pair-transplants.json.gz.b64').read_text()))):
    q=z['target'];A=q['parent'];old=es(A['edges']);E=es(q['edges']);n=q['n'];M=dict(q['survivor_map']);B=dict(q['new_module_map']);x=q['right_target'];D=set(q['removed_bodies'])
    assert set(M)==set(range(A['n']))-D and len(set(M.values()))==len(M)==A['n']-22 and n==A['n']-11
    R0=set(A['right']);P0=set(A['probes']);R={M[v]for v in R0};ps={M[v]for v in P0};assert not D&(R0|P0) and len(ps)==4 and cl(ps)<=E
    H,h,_=g['graph6']('Hajos_pair_of_K6');assert R==set(range(h)) and H=={f for f in E if set(f)<=R}
    F={e(M[u],M[v])for u,v in old if not {u,v}&D}
    t=q['wider_probes'];assert len(t)in (3,4) and set(t)<=P0 and x in R0
    assert {p for p in P0 if e(p,x)not in old}==set(t)
    gone=[b for b in A['modules']if b['right']==x]
    assert len(gone)==2 and D=={v for b in gone for j,v in b['short_map'].items()if int(j)<11}
    S={B[j]for j in range(11)};assert S.isdisjoint(M.values()) and S|set(M.values())==set(range(n))
    assert {B[11+j]for j in range(len(t))}=={M[v]for v in t} and B[11+len(t)]==M[x]
    H0={f for f in E if set(f)<=S};join(H0,S,6)
    holes={B[v]for v in q['right_holes']};assert len(holes)==9
    add=H0|{e(M[x],v)for v in holes}|{e(M[p],v)for p,v in it.product(t,S-holes)}
    assert F|add==E and not F&add
    cover=set()
    for b in A['modules']:
        y=b['right']
        if y==x:continue
        V={M[v]for j,v in b['short_map'].items()if int(j)<11}
        assert len(V)==11 and V.isdisjoint(R|ps)
        join({f for f in E if set(f)<=V},V,6)
        for p in b['probes']:
            assert all(e(M[p],v)in E or e(M[y],v)in E for v in V)
            cover.add((M[p],M[y]))
    cover|={(M[v],M[x])for v in t}
    assert cover=={(p,v)for p,v in it.product(ps,R)if e(p,v)not in E}
    # The six right hues must be avoided by all four actual probes.
    # Wide cover is exact as each participates on the same two body sites.
    assert len(E)==len(q['edges'])
    u['colour'](n,E,q['colouring10'],10);J,W,_=u['draw'](z,E)
    real={M[v]for v in A['designated_actual_right']}|ps
    assert all(J.count(v)==1 for v in real)
    assert q['now_literal']==(J.count(M[x])==1)
    print('wide fan transplant on sparse right',n,len(E),len(J),list(map(len,W)),len(t),q['now_literal'])
