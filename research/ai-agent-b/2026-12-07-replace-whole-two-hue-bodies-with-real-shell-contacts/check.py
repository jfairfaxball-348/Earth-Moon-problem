"""Replay actual multi-target eight-colour modules and their batched matching coverage."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
u=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))['u']
e,es,cl,join=map(u.get,('edge','es','cli','join_pentagon'))
o=json.loads(gzip.decompress(base64.b64decode((P/'native-batched-conflicts.json.gz.b64').read_text())))
templates={}
for k,z in o['templates'].items():
    D=es(z['donor_body']);join(D,range(10),5)
    p=[10,11];r=z.get('right_batch',z.get('right_pair'));P0=list(map(es,[z['edges_part1'],z['edges_part2']]))
    S=set(z['common_contacts']);T=set(z['right_contacts']);assert not S&T and S|T==set(range(10))
    E=D|cl(p)|es(it.product(p,S))|es(it.product(r,T))
    assert E==set.union(*P0)==es(z['edges']) and z['n']==12+len(r)
    assert not P0[0]&P0[1];u['sheets'](z['n'],*P0);u['colour'](z['n'],E,z['colouring9'],9)
    ghost=[es(W)for W in z['ghost_pages']]
    for W,G in zip(P0,ghost,strict=True):
        ok,L=nx.check_planarity(nx.Graph(sorted(W|G)));assert ok;L.check_structure()
    templates[k]=len(r),sorted(E-cl(p))
    print('checked native batch on',len(r),'right terminals',z['n'],len(E),list(map(len,P0)))
for y in o['targets']:
    h=y['right_n'];R=set(range(h));p=set(range(h,h+4));F=es(y['frame']);n=y['n'];J=y['physical_map']
    right=es(y['right_edges']);assert right=={f for f in F if set(f)<=R} and cl(p)<=F
    source=es(y['source_right_edges'])
    A=nx.Graph(source);K={v for v in A if A.degree[v]==9};V=set(A)-K;assert len(K)==3 and source==es(A.subgraph(V).edges)|cl(K)|es(it.product(K,V))
    core=(cl((0,1,2,3))-{(0,3)})|(cl((0,4,5,6))-{(0,6)})|{(3,6)}
    assert nx.is_isomorphic(A.subgraph(V),nx.Graph(core))
    M=y['right_map'];assert set(M)==R and all(M[u]!=M[v]for u,v in source)
    assert right=={e(M[u],M[v])for u,v in source}
    assert all(y['right_word'][u]!=y['right_word'][v]for u,v in right) and max(y['right_word'])<7
    # The linked-diamond bank joined to K3 needs seven hues: the two
    # equality tips contradict their actual bridge under three hues.
    # A colouring of its nonloop quotient would colour the source.
    assert set(J)==set(range(n)) and all(J.count(v)==1 for v in p)
    W=[set(),set()];E=F.copy();seen=set()
    for f,k in zip(sorted(F),y['frame_bits'],strict=True):
        W[int(k)].add(e(J.index(f[0]),J.index(f[1])))
    for i,(k,pp,rr,slots,pattern) in enumerate(y['modules']):
        count,local=templates[k];D=list(range(h+4+10*i,h+4+10*(i+1)))
        assert len(set(rr))==count and set(rr)<=R and len(pp)==2 and set(pp)<=p
        target=D+pp+rr;phys=[J.index(v)for v in D+pp]+slots
        assert [J[v]for v in phys]==target
        for (a,b),bit in zip(local,pattern,strict=True):
            E.add(e(target[a],target[b]));W[int(bit)].add(e(phys[a],phys[b]))
        a,b=sorted(pp)
        seen|={(a,b,e(x,z))for x,z in it.combinations(rr,2)}
    need={(a,b,e(x,z))for a,b in it.combinations(sorted(p),2)for x,z in it.product(R,R)if x!=z and e(a,x)not in F and e(b,z)not in F}
    assert need<=seen
    # Four distinct probe hues and at least seven right hues in nine
    # colours share >=2 hues. The associated batch module has no body
    # vertex able to use either common hue, leaving only seven for eight.
    assert len(E)==y['edge_count'] and E=={e(J[a],J[b])for W0 in W for a,b in W0} and len(E)==sum(map(len,W))
    u['sheets'](len(J),*W);u['colour'](n,E,list(map(int,y['colouring10'])),10);u['colour'](len(J),set.union(*W),list(map(int,y['colouring9'])),9)
    print('batched right-hue matching',n,len(E),len(J),list(map(len,W)),len(need),len(y['modules']))

A,B=o['targets'];assert not A['trades'] and A['right_map']==B['right_map'] and A['right_edges']==B['right_edges']
old=A['n'];extra=set()
for z in B['trades']:
    assert z['old_n']==old and z['removed_whole_body_count']>0
    old-=10*z['removed_whole_body_count'];extra.add(tuple(z['added_direct']))
assert old==B['n'] and es(B['frame'])==es(A['frame'])|extra and len(extra)==len(B['trades'])
assert len(A['modules'])-len(B['modules'])==sum(z['removed_whole_body_count']for z in B['trades'])
print('actual new right–probe shell edges',sorted(extra))
