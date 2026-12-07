"""Independently rebuild a ten-colour construction from native eight-colour pair-conflict bodies."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
u=runpy.run_path(str(P.parent/'2026-12-07-give-the-real-tetrahedron-a-roomier-private-donor'/'check.py'))['u']
e,es,cl,join=map(u.get,('edge','es','cli','join_pentagon'))
obj=json.loads(gzip.decompress(base64.b64decode((P/'pair-clash-and-composition.json.gz.b64').read_text())))
ch=obj['cartridge'];A=es(ch['donor_body']);S=set(ch['common_contacts']);T=set(ch['right_contacts']);p=[10,11];r=[12,13]
assert S|T==set(range(10)) and not S&T and len(A)==40
join(A,range(10),5)
W=list(map(es,[ch['edges_part1'],ch['edges_part2']]))
expected=A|cl(p)|es(it.product(p,S))|es(it.product(r,T))
assert set.union(*W)==es(ch['edges'])==expected and not W[0]&W[1]
u['sheets'](14,*W);u['colour'](14,expected,ch['colouring9'],9)
for G,H in zip(W,map(es,ch['ghost_pages']),strict=True):
    yes,rot=nx.check_planarity(nx.Graph(sorted(G|H)));assert yes;rot.check_structure()
local=sorted(expected-cl(p))
for row in obj['targets']:
    J=row['physical_map'];n=row['n'];N=len(J);R=set(row['right']);P0=set(row['probes']);F=es(row['frame'])
    assert len(R)==10 and len(P0)==4 and R|P0==set(range(14))
    D={f for f in F if set(f)<=R};Y=nx.Graph(D);K={v for v in R if Y.degree[v]==9};assert len(K)==3
    V=R-K
    H=(cl((0,1,2,3))-{(0,3)})|(cl((0,4,5,6))-{(0,6)})|{(3,6)}
    assert nx.is_isomorphic(Y.subgraph(V),nx.Graph(H))
    assert D==(es(Y.subgraph(V).edges)|cl(K)|es(it.product(K,V)))
    # The linked diamonds rule out three colours on their seven labels;
    # the joined K3 forces three more. Thus at least seven right hues.
    assert cl(P0)<=F
    seen=set();W=[set(),set()];F0=sorted(F);E=set(F)
    assert len(row['frame_bits'])==len(F0)
    for (a,b),bit in zip(F0,row['frame_bits'],strict=True):W[int(bit)].add(e(J.index(a),J.index(b)))
    for i,(p0,p1,x,y,ix,iy,pattern) in enumerate(row['modules']):
        b=14+10*i;coords=[*range(b,b+10),p0,p1,x,y]
        assert {p0,p1}<=P0 and p0<p1 and {x,y}<=R and x<y
        assert not (e(p0,x)in F or e(p1,y)in F) or not (e(p0,y)in F or e(p1,x)in F)
        seen.add((p0,p1,x,y))
        I=[J.index(v)for v in coords[:12]]+[ix,iy]
        assert [J[k]for k in I]==coords and len(pattern)==len(local)
        for (u0,v0),bit in zip(local,pattern,strict=True):
            E.add(e(coords[u0],coords[v0]));W[int(bit)].add(e(I[u0],I[v0]))
    needed={(a,b,*e(x,y))for a,b in it.combinations(sorted(P0),2)for x,y in it.product(R,R)if x!=y and e(a,x)not in F and e(b,y)not in F}
    assert seen==needed and len(seen)==len(row['modules'])
    # In a nine-word, four distinct probe hues and >=7 right hues
    # intersect in at least two colours. Their corresponding cartridge
    # loses both hues on every body vertex, impossible for its 8-colour body.
    assert set(J)==set(range(n)) and all(J.count(p0)==1 for p0 in P0)
    assert len(E)==row['edge_count'] and E=={e(J[a],J[b])for Y0 in W for a,b in Y0} and len(E)==sum(map(len,W))
    u['sheets'](N,*W);u['colour'](N,set.union(*W),list(map(int,row['colouring9'])),9);u['colour'](n,E,list(map(int,row['colouring10'])),10)
    print('eight-hue cartridge composition',n,len(E),N,list(map(len,W)),len(seen))
