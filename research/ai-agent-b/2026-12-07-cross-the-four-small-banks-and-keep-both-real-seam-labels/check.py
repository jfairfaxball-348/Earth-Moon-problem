import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def read(path):return json.loads(gzip.decompress(base64.b64decode(path.read_text())))
def e(a,b):return tuple(sorted((a,b)))
def es(V):return {e(*f)for f in V}
def K(V):return {e(a,b)for a,b in it.combinations(V,2)}
def cover(q,original=None):
    n=q['n'];J=q['quotient_map'];C=q['colouring9'];S=[es(q[f'edges_part{i}'])for i in (1,2)]
    assert len(J)==len(C)==n and set(C)<=set(range(9)) and not S[0]&S[1]
    B=set.union(*S);F={e(J[a],J[b])for a,b in B}
    assert len(B)==len(F)==sum(map(len,S)) and all(a!=b for a,b in F)
    X=[es(U)for U in q['cross_bank_edges']]
    assert all(A<=B for A,B in zip(X,S,strict=True))
    U={e(J[a],J[b])for W in X for a,b in W}
    if original is not None:assert F-U==original
    for W in S:
        G=nx.Graph(sorted(W));G.add_nodes_from(range(n));ok,R=nx.check_planarity(G);assert ok;R.check_structure()
        assert all(C[a]!=C[b]for a,b in W)
    return F,U,list(map(len,S))
def first(root):
    a=root['source'];q=root['physical'];T=es(a['edges']);d=a['donor'];D=es(d['edges'])
    assert a['n']==82 and len(T)==474 and d['n']==19 and len(D)==85
    Q={f for f in D if max(f)<11}|{(0,2)}
    H=nx.Graph(Q);S={u for u,k in H.degree if k==10};V=H.subgraph(set(H)-S)
    assert len(S)==6 and len(V)==5 and nx.is_connected(V)and all(k==2 for u,k in V.degree)
    assert D==(Q-{(0,2)})|(K([0,*range(11,19)])-{(0,11)})|{(2,11)}
    f=dict(a['frame_map']);L=[f[v]for v in (0,1,2,3,16)];R=[f[v]for v in range(4,12)]
    o,g,u=a['output'],a['borrow'],a['unguarded'];assert (o,g,u)==(17,9,0)
    G=es(a['frame']);F=G.copy();assert K(L)|K(R)|{e(g,o)}<=F
    owner={};rows=set()
    for Z in a['rows']:
        w=Z['row'];J=dict(Z['mapping']);p,r=J[19],f[w['reserve']];rows.add(p)
        assert p!=u and p in L and set(J)==set(range(20))and len(set(J.values()))==20
        m=set(w['omit']);assert {J[v]for v in m}=={r,g,o}
        assert all(e(p,v)in G or e(r,v)in G for v in R if v!=g)
        E=D|{e(19,v)for v in set(range(19))-m};assert E==es(w['edges'])
        F|={e(J[u],J[v])for u,v in E}
        for v in set(J.values())-set(f.values()):
            assert v not in owner;owner[v]=p
    assert rows==set(L)-{u} and F==T
    X,Y,W=cover(q,T);J=q['quotient_map'];c=a['ten']
    assert q['n']==98 and len(X)==477 and len(Y)==3 and J.count(o)==J.count(g)==1
    assert all(owner[u]!=owner[v] and J.count(u)==J.count(v)==1 for u,v in Y)
    assert len(c)==82 and set(c)<=set(range(10)) and all(c[u]!=c[v]for u,v in X)
    print('82 exact-ten labels / 477 edges; native proper-nine 98',W)
def second(z):
    old=read(P.parent/'2026-12-07-keep-all-793-edges-while-coalescing-actual-probes'/'smaller-cross-bank-coalescence.json.gz.b64')
    E=es(old['base']['edges']);o=old['original'];I=o['quotient_map'];H=[es(B)for B in o['cross_bank_edges']]
    F={e(I[u],I[v])for W in H for u,v in W}
    X,Y,W=cover(z,E);assert Y==F and X==E|F and X==es(z['target']['edges'])
    J=z['quotient_map'];assert z['n']==163 and J.count(18)==J.count(19)==1
    print('135 exact-ten labels / 793 edges; native proper-nine 163',W)
if __name__=='__main__':
    first(read(P/'A-four-bank-cross-packed.json.gz.b64'));second(read(P/'physical-163-certificate.json.gz.b64'))
