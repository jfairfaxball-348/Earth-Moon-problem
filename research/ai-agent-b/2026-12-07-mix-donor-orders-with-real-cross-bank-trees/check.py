"""Verify the mixed-size five-bank colour argument and physical links."""
import base64,gzip,importlib.util,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def raw(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))
def e(a,b):
    assert a!=b
    return tuple(sorted((a,b)))
def es(v):return {e(*f)for f in v}
def clique(L):return {e(a,b)for a,b in it.combinations(L,2)}
def iload(path,name):
    s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def code(z):
    x=z['target'];E=es(x['edges']);m=x['n'];t=x['colouring10']
    assert (m,len(E),z['n'])==(385,2295,445)
    A=P.parent/'2026-12-07-a-smaller-screened-five-bank-target'
    B=P.parent/'2026-12-07-spread-safe-shared-roles-across-physical-wings'
    q=[raw(A/'actual-axis-spread-five-banks-325-1937.json.gz.b64'),raw(B/'actual-axis-spread-five-banks-425-2527.json.gz.b64')]
    b=[raw(A/'actual-healed-single-reserve-65-311.json.gz.b64'),raw(B/'actual-healed-probe-ready-chain-85-409.json.gz.b64')]
    hist=iload(B/'check.py','prior_banks')
    for i in (0,1):
        D=hist.mod.verified(b[i],P.parent/'2026-12-07-build-k8-free-ore-cones')
        assert D==es(q[i]['donor']) and b[i]['n']==(65,85)[i]
    k=x['skeleton'];L=k['left'];R=k['right'];g=k['borrow'];O=k['outputs'];V=k['reserves']
    T=clique(L)|clique(R);F0=es(k['frame_edges']);X={e(p,v)for p,v in it.product(L,R)}-F0
    assert T<=F0 and all(e(p,g)in X for p in L)
    F=F0|{e(r,v)for p,r in zip(L,V,strict=True)for v in R if v!=g and e(p,v)in X}
    assert len(F)==73 and F< E
    assert sum(x['types'])==3 and set(x['types'])=={0,1}
    B0=[]
    for k,p,r,I in zip(x['types'],L,V,x['maps'],strict=True):
        tile=q[k]['tile'];H=[tile['probe'],*tile['outputs'],tile['borrow'],tile['reserve']]
        assert len(I)==len(set(I))==tile['n'] and [I[v]for v in H]==[p,*O,g,r]
        D=es(q[k]['donor']);S=set(range(tile['n']))-{tile['probe'],*H[1:]}
        U=D|{e(tile['probe'],u)for u in S}
        assert U==es(tile['edges']);U={e(I[u],I[v])for u,v in U}
        B0.append(set(I)-set(range(20)))
        assert not F&U
        F|=U
    assert F==es(x['nominal_edges']) and len(F)==2287 and F<=E
    n=z['n'];J=z['quotient_map'];c=z['colouring9'];G=[es(z[f'edges_part{i}'])for i in (1,2)]
    X=[es(J0)for J0 in z['cross_bank_edges']];M=lambda f:e(J[f[0]],J[f[1]])
    assert len(J)==n and set(J)==set(range(m)) and sum(map(len,G))==len(E) and not G[0]&G[1]
    assert E=={M(f)for H in G for f in H} and F=={M(f)for H,S in zip(G,X,strict=True)for f in H-S}
    owner={v:i for i,D in enumerate(B0)for v in D}
    assert len(owner)==m-20==sum(map(len,B0))
    for H,S in zip(G,X,strict=True):
        assert S<=H and len(S)==4
        W=nx.Graph();W.add_nodes_from(range(n));W.add_edges_from(H)
        ok,Q=nx.check_planarity(W);assert ok;Q.check_structure()
        A=nx.Graph();A.add_nodes_from(range(5))
        for f in S:
            u,v=M(f)
            assert J.count(u)==J.count(v)==1 and owner[u]!=owner[v]
            A.add_edge(owner[u],owner[v])
        assert nx.is_tree(A)
    assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v]for H in G for u,v in H)
    assert len(t)==m and set(t)<=set(range(10)) and all(t[u]!=t[v]for u,v in E)
    print('mixed 65,65,85,85,85; exact-ten 385/2295; native proper-nine 445',list(map(len,G)))

if __name__=='__main__':
    import sys
    z=raw(P/'physical-mixed-445-exact-385.json.gz.b64')
    if '--emit-euler' in sys.argv:
        T=z['target']
        print(T['n'],len(T['edges']))
        for a,b in T['edges']:print(a,b)
    else:
        code(z)
