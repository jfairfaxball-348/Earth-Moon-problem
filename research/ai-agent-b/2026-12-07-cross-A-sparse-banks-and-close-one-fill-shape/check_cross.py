import base64,gzip,importlib.util,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def raw(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))
def e(u,v):return tuple(sorted((u,v)))
def es(F):return {e(*f)for f in F}
def cl(V):return {e(a,b)for a,b in it.combinations(V,2)}

def donor(d):
    A=P.parent/'2026-12-07-build-k8-free-ore-cones'
    S=importlib.util.spec_from_file_location('original_body',A/'audit.py')
    H=importlib.util.module_from_spec(S);S.loader.exec_module(H)
    q=raw(A/'literal-no-K8-27-129.json.gz.b64');X,n=H.network(q);R=set.union(*X);assert n==27 and len(R)==129
    # The neutral join-coordinate change substitutes 2 for 3 on two
    # spokes after deleting the 2-3 join edge; any eight-word on the
    # unaltered donor side of that join forces those labels equal.
    mov=q['splice_steps'][0];assert set(mov['deleted_bridge'])=={2,3} and {18,19}<=set(mov['anchor_map'])
    assert {(3,18),(3,19)}<=R and not R&{(2,18),(2,19)}
    R=(R-{(3,18),(3,19)})|{(2,18),(2,19)}
    def splice(E,old,bridge,I):
        h=I[0];a,b=old;assert h in old and old in E
        v=next(x for x in old if x!=h);w=next(x for x in bridge if x!=v)
        assert v in bridge and w in I and I[0]!=w
        assert len(set(I))==9 and set(I[1:]).isdisjoint({u for f in E for u in f})
        return (E-{old})|(cl(I)-{e(h,w)})|{bridge}
    R=splice(R,(17,23),(23,30),d['blocks'][0])
    for t in d['moves']:
        R=splice(R,tuple(t['old']),tuple(t['bridge']),t['image'])
    assert len(R)==234 and R==es(d['edges'])
    H.plane([es(f)for f in d['pages']],51);H.color(d['nine'],9,51,R)
    assert set.union(*(es(f)for f in d['pages']))==R
    return R

def check(z):
    q=z['base'];v=z['physical'];D=donor(q['donor'])
    m=q['n'];t=q['ten'];E=es(q['edges']);F=es(q['frame'])
    L=[0,1,2,3,16];R=list(range(4,12));r=[12,13,14,15,17];g=9;O=[18,19]
    assert cl(L)|cl(R)|cl([g,*O])<=F
    U=F.copy();B=[]
    for x,y,H in zip(L,r,q['rows'],strict=True):
        c=H['row'];J=dict(H['mapping']);S=set(c['omit'])
        assert set(J)==set(range(52))and len(set(J.values()))==52
        assert J[51]==x and {J[h]for h in S}=={y,g,*O}
        assert all(e(x,w)in F or e(y,w)in F for w in R if w!=g)
        A=D|{e(51,u)for u in set(range(51))-S};assert A==es(c['edges'])
        U|={e(J[a],J[b])for a,b in A};B.append(set(J.values())-set(range(20)))
    assert U==E and (m,len(E))==(255,1481)
    n=v['n'];M=v['quotient_map'];c=v['colouring9']
    assert len(M)==n==336 and set(M)==set(range(m)) and M.count(18)==M.count(19)==1
    H=[es(v[f'edges_part{j}'])for j in (1,2)];S=[es(w)for w in v['cross_bank_edges']]
    Z=lambda f:e(M[f[0]],M[f[1]])
    assert len(set.union(*H))==sum(map(len,H))==1489 and set.union(*H)==(set.union(*H)-set.union(*S))|set.union(*S)
    assert E=={Z(f)for P0,S0 in zip(H,S,strict=True)for f in P0-S0}
    assert cl([9,18,19])<={Z(f)for X in H for f in X}
    own={v:i for i,A in enumerate(B)for v in A};assert len(own)==sum(map(len,B))==235
    for P0,S0 in zip(H,S,strict=True):
        assert S0<=P0 and len(S0)==4
        G=nx.Graph(sorted(P0));G.add_nodes_from(range(n))
        a,b=nx.check_planarity(G);assert a;b.check_structure()
        W=nx.Graph();W.add_nodes_from(range(5))
        for f in S0:
            a,b=Z(f)
            assert a in own and b in own and own[a]!=own[b] and M.count(a)==M.count(b)==1
            W.add_edge(own[a],own[b])
        assert nx.is_tree(W)
    U=set.union(*H);F={Z(a)for a in U}
    assert len(U)==len(F)==1489 and len(t)==m and set(t)<=set(range(10)) and all(t[u]!=t[v]for u,v in F)
    assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v]for u,v in U)
    print('A-based exact 255/1489 with actual 336-label nine-coloured lift',list(map(len,H)), 'and both output labels unsplit')


def check_overlap(a,z):
    q=a['base'];o=a['physical'];Q=es(q['edges']);V=es(z['target']['edges']);X=z['target'];m,n=X['n'],z['n']
    h=z['original_to_quotient'];J=z['map_to_quotient'];L=z['physical_clusters'];t=X['colouring10'];c=z['colouring9']
    assert (m,n,len(V))==(254,305,1486)
    assert set(h)==set(range(m)) and len(h)==255 and len(J)==len(L)==n and set(J)==set(range(m))
    assert sorted(v for A in L for v in A)==list(range(336))
    assert all({h[o['quotient_map'][w]]for w in A}=={j}for A,j in zip(L,J,strict=True))
    assert [A for A in z['quotient_partition']if len(A)>1]==[[48,243]]
    assert h[48]==h[243] and any({48,243}<={o['quotient_map'][w]for w in A}for A in L)
    # Pulling back along h preserves all old inequalities.
    assert all(h[u]!=h[v]for u,v in Q) and {e(h[u],h[v])for u,v in Q}<=V
    W=[es(z[f'edges_part{i}'])for i in (1,2)]
    assert sum(map(len,W))==len(V) and not W[0]&W[1] and {e(J[u],J[v])for P0 in W for u,v in P0}==V
    for W0 in W:
        G=nx.Graph(sorted(W0));G.add_nodes_from(range(n));a0,p=nx.check_planarity(G);assert a0;p.check_structure()
        assert all(c[u]!=c[v]for u,v in W0)
    assert len(c)==n and set(c)<=set(range(9)) and len(t)==m and set(t)<=set(range(10)) and all(t[u]!=t[v]for u,v in V)
    print('original bank labels 48 and 243 share one physical vertex;',m,'exact-ten labels,',n,'proper-nine physical labels',list(map(len,W)))

if __name__=='__main__':
    a=raw(P/'A-sparse-crossed.json.gz.b64');check(a);check_overlap(a,raw(P/'actual-shared-private-overlap.json.gz.b64'))
