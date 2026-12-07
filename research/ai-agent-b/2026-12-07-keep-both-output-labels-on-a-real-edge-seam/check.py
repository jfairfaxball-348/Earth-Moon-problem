"""Independent literal lower, upper, frame, and no-two-wing replay."""
import base64,gzip,importlib.util,itertools as it,json,subprocess,sys
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
Q=P.parent/'2026-12-07-one-guard-inequality-and-probe-ready-q-growth'
S=importlib.util.spec_from_file_location('root_induction',Q/'check.py')
mod=importlib.util.module_from_spec(S);S.loader.exec_module(mod)

def raw(f):
    return json.loads(gzip.decompress(base64.b64decode((P/(f+'.json.gz.b64')).read_text())))

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def C(S):
    return {e(u,v)for u,v in it.combinations(S,2)}

def inspect(z,root):
    n=z['n'];E={tuple(f)for f in z['edges']};B=mod.verified(root,P.parent/'2026-12-07-build-k8-free-ore-cones')
    assert (n,len(E))==(325,1938) and len(B)==311 and B=={tuple(f)for f in z['donor']}
    d=z['tile'];m=d['n']-1;p=d['probe'];H=[*d['outputs'],d['borrow'],d['reserve']]
    assert m==p==65 and len(set(H))==4 and all(0<=u<m for u in H)
    A={tuple(f)for f in d['edges']};assert A==B|{e(p,v)for v in range(m)if v not in H}
    assert all(not set(H[:3])&set(J) and H[3] in J for J in root['k8_cliques'])
    # The two shared outputs are in different real repaired Q
    # wings; the borrowed label is in the old safe root.
    assert H[2] in root['k8free_output_region']
    assert len({next(i for i,t in enumerate(root['repaired_Q_splices'])if u in t['map'] and u!=t['hinge'])
                for u in H[:2]})==2
    s=z['skeleton'];L=s['left'];R=s['right'];O=s['outputs'];V=s['reserves'];b=s['borrow']
    assert (len(L),len(R),len(O),len(V))==(5,8,2,5) and b in R
    assert sorted(L+R+O+V)==list(range(20))
    P0=[{tuple(f)for f in W}for W in s['frame_pages']]
    assert not P0[0]&P0[1] and list(map(len,P0))==[43,35]
    for W in P0:
        assert nx.check_planarity(nx.Graph(sorted(W)))[0]
    F=set.union(*P0);F0={f for f in F if set(f)<=set(L)|set(R)}
    assert F0=={tuple(f)for f in s['frame_edges']} and C(L)|C(R)<=F0
    G={e(u,v)for u,v in it.product(L,R)}-F0
    assert all(e(u,b)in G for u in L) and G=={tuple(f)for f in s['nonedges']}
    required={e(q,v)for u,q in zip(L,V,strict=True)for v in R if v!=b and e(u,v)in G}
    extras={e(u,v)for u,v,j in z['extra_true_reserve_spokes']}
    seam=e(*O);assert seam==tuple(z['true_output_seam']) and seam in P0[1]
    assert F-F0==required|extras|{seam} and not required&extras
    local=e(*d['outputs']);assert local==tuple(z['local_seam']) and local not in B
    donor_pages=[{tuple(f)for f in root[f'edges_part{j}']}for j in (1,2)]
    assert all(nx.check_planarity(nx.Graph(sorted(W|{local})))[0]for W in donor_pages)
    assert all(e(u,v)in P0[j]for u,v,j in z['extra_true_reserve_spokes'])
    whole=F.copy();Z=set(range(20))
    assert len(z['maps'])==len(L)
    for u,q,M in zip(L,V,z['maps'],strict=True):
        assert len(M)==len(set(M))==m+1 and M[p]==u
        assert [M[v]for v in H]==O+[b,q]
        assert set(M)&Z=={u,q,b,*O}
        whole|={e(M[x],M[y])for x,y in A};Z.update(M)
    assert Z==set(range(n)) and whole==E
    c=z['colouring10'];assert len(c)==n and all(0<=x<10 for x in c) and all(c[u]!=c[v]for u,v in E)
    # In a nine-word the K5 and K8 share >=4 hues, only one of
    # which can be the hue of b. The matching right vertex of each
    # other shared hue is a nonedge to its left mate, but adjacent
    # to that mate's true reserve. Native exact-nine donors and
    # probe contacts force those >=3 distinct hues at two outputs.
    G=nx.Graph(sorted(E));K=[set(S)for S in nx.find_cliques(G)if len(S)>=8]
    assert K and all(len(S)==8 for S in K)
    assert min(len(set(G[u])&set(G[v]))for u,v in E)>=2
    M={v:set(G[v])for v in range(n)}
    for u,v in it.combinations(range(n),2):
        if v in M[u]:continue
        N=M[u]&M[v]
        if len(N)<7:continue
        A=M[u]|M[v]
        assert not any(max(map(len,nx.find_cliques(G.subgraph(N-S))),default=0)>=7 for S in K if S<=A)
    print(n,len(E),'exact ten, native shared frame',list(map(len,P0)),'no weak edges or two-wing hits')
    if len(sys.argv)>1:
        stream=f'{n} {len(E)}\n'+''.join(f'{u} {v}\n'for u,v in sorted(E))
        r=subprocess.run([sys.argv[1]],input=stream,text=True,check=True,capture_output=True,timeout=60)
        assert r.stdout.startswith('NO_DENSITY_VIOLATION')
        print(r.stdout.strip())


def check_lift(z,q):
    W=[{tuple(f)for f in z[f'edges_part{i}']}for i in (1,2)]
    n=z['n'];J=z['quotient_map']
    assert n==378 and list(map(len,W))==[967,971]and not W[0]&W[1]
    assert len(J)==n and set(J)==set(range(325))and J[:20]==list(range(20))
    for H in W:
        G=nx.Graph(sorted(H));G.add_nodes_from(range(n))
        ok,R=nx.check_planarity(G);assert ok;R.check_structure()
    E=set.union(*W);F={tuple(p)for p in q['edges']}
    assert len(E)==len(F) and {e(J[u],J[v])for u,v in E}==F
    c=z['colouring9']
    assert len(c)==n and all(0<=u<9 for u in c) and all(c[u]!=c[v]for u,v in E)
    assert all(J.count(w)==1 for w in q['skeleton']['outputs'])
    assert e(*q['true_output_seam']) in W[1]
    print(n,'literal proper-nine lift;',len(F),'edges; both outputs physical throughout')


if __name__=='__main__':
    old=P.parent/'2026-12-07-a-smaller-screened-five-bank-target'/'actual-healed-single-reserve-65-311.json.gz.b64'
    root=json.loads(gzip.decompress(base64.b64decode(old.read_text())))
    z=raw('exact-true-seam-five-bank-325-1938')
    inspect(z,root)
    check_lift(raw('true-output-seam-lift-378'),z)
