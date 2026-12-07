"""Verify four actual probes with shared bodies for each pair and right target."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
h=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))
u,e,es,cl,join=map(h.get,('u','e','es','cl','join'))
def right_six(R,F):
    C=es(e(v,(v+1)%5)for v in range(5))
    M=C|{e(a,5+b)for g in C for a,b in (g,g[::-1])}|{e(v,10)for v in range(5,10)}
    if R==set(range(13)):
        assert F==M|{(11,12)}|{e(v,w)for v,w in it.product(range(11),(11,12))}
        # Recolour a hypothetical three-colouring's original apex-hue vertices
        # with their clone hues. This would two-colour the old pentagon.
    elif R==set(range(11)):
        A=set(range(6));B={0,6,7,8,9,10}
        assert F==(cl(A)-{(0,1)})|(cl(B)-{(0,6)})|{(1,6)}
        # Both deleted endpoints equal the shared apex in a five-word.
        # The actual new bridge forces them to differ.
    elif R==set(range(24)):
        N=M|{e(v,11+w)for g in M for v,w in (g,g[::-1])}|{(u,22)for u in range(11,22)}
        assert F==N|{(u,23)for u in range(23)}
        # Applying the explicit Mycielski recolouring twice forces five
        # colours on N, and its joined universal vertex adds one.
    else:
        assert R==set(range(9))
        D=(cl((0,1,2,3))-{(0,3)})|(cl((0,4,5,6))-{(0,6)})|{(3,6)}
        assert F==D|{(7,8)}|{e(v,w)for v,w in it.product(range(7),(7,8))}
        # In a proper three-word each diamond's omitted tips would match.
        # The bridge between the two outer tips rules it out.
def one(z):
    q=z['target'];E=es(q['edges']);n=q['n'];R=set(q['right']);P0=q['probes'];S=set(P0);F=es(q['direct_edges'])
    assert len(S)==len(P0)==4 and cl(S)<=F<=E and all({a,b}<=R|S for a,b in F)
    right_six(R,{f for f in F if set(f)<=R})
    pairs=[set(p)for p in q['pairs']];assert len(pairs)==2 and all(len(p)==2 for p in pairs) and not pairs[0]&pairs[1] and set.union(*pairs)==S
    H=set();roles=set(R)|S;expected=F.copy()
    for b in q['modules']:
        M={int(k):v for k,v in b['short_map'].items()};D={M[v]for v in range(11)};T=set(b['probes']);r=b['right']
        assert len(D)==11 and not D&roles and r in R and M[13]==r and (T in pairs or len(T)==1)
        assert len(D)==11 and not D&roles and r in R and T<=S and T==set(M.values())-(D|{r})
        roles|=D;V={f for f in E if set(f)<=D};join(V,D,6);expected|=V
        for p in T:
            assert (p,r)not in H and e(p,r)not in F
            G={v for v in D if e(p,v)not in E}
            assert G<={M[v]for v in b['holes']}
            assert all(e(v,r)in E for v in G)
            expected|={e(p,v)for v in D-G}
            H.add((p,r))
        expected|={e(r,M[v])for v in b['holes']}
    assert roles==set(range(n)) and expected==E
    assert H=={(p,v)for p in S for v in R if e(p,v)not in F}
    # Every virtual probe–right edge follows in a putative nine-colouring.
    # The six required right hues disallow at least six hues at all probes,
    # leaving three for the actual four-clique.
    u['colour'](n,E,q['colouring10'],10);J,W,_=u['draw'](z,E);assert all(J.count(v)==1 for v in S)
    design=q['designated_by_probe_pair'];all_sites=set(sum(design,[]))
    assert len(design)==2 and len(all_sites)==len(q['designated_actual_right'])>=3
    assert all_sites==set(q['designated_actual_right']) and all(J.count(v)==1 for v in all_sites)
    W=list(map(es,q['right_complementary_quiet_pages']))
    assert set.union(*W)==F and not W[0]&W[1]
    u['sheets'](len(R)+4,*W)
    W=list(map(es,[z['edges_part1'],z['edges_part2']]))
    frame_W=list(map(es,q['right_complementary_quiet_pages']))
    for i,L0 in enumerate(design):
        for a in L0:
            assert a in R and all(a not in f for f in frame_W[i^1])
            assert all(e(a,p)in F for p in pairs[i^1])
            rows=[k for k in q['modules']if k['right']==a]
            assert len(rows)==1 and set(rows[0]['probes'])==pairs[i] and rows[0]['native']
    common=sum(len(b['probes'])==2 for b in q['modules'])
    actual=sum(J.count(v)==1 for v in R if any(b['right']==v for b in q['modules']))
    print('four actual probes with paired common fans',n,len(E),len(J),list(map(len,W)),common,actual)
for z in json.loads(gzip.decompress(base64.b64decode((P/'four-probe-common-fans.json.gz.b64').read_text()))):one(z)
