import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(u,v):return tuple(sorted((u,v)))
def es(F):return {e(*f)for f in F}
def K(V):return {e(u,v)for u,v in it.combinations(V,2)}
def read(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))
def check(z):
    q=z['target'];n=q['n'];J=z['quotient_map'];E=es(q['edges']);T=q['ten'];b=q['borrow'];L=list(range(5));R=list(range(5,13))
    F=es(q['frame']['frame']);U=F.copy();D=[];probes=[]
    assert n==33 and K(L)|K(R)<=F and b in R
    s=q['singleton'];assert s in L and all(e(s,x)in F for x in R if x!=b)
    for A in q['modules']:
        p=A['p'];probes.append(p)
        H=A['chart'];R0=A['reserves'];I=dict(A['map']);X=es(H['edges'])
        Q={f for f in X if max(f)<11};G=nx.Graph(sorted(Q));V={v for v,k in G.degree if k==10};W=G.subgraph(set(G)-V)
        assert len(V)==6 and len(W)==5 and nx.is_connected(W)and all(k==2 for v,k in W.degree)
        assert len(R0)==3 and p in L and I[11]==p and len(set(I.values()))==12
        assert {I[v]for v in H['omit']}=={b,*R0}
        assert X==Q|{e(11,u)for u in set(range(11))-set(H['omit'])}
        assert all(e(p,w)in F or all(e(r,w)in F for r in R0)for w in R if w!=b)
        D.append(set(I.values())-set(range(19)));U|={e(I[u],I[v])for u,v in X}
    assert len(probes)==len(set(probes))==2 and s not in probes and len(U)==181
    assert len(T)==n and set(T)<=set(range(10)) and all(T[u]!=T[v]for u,v in E)
    m=z['n'];P=[es(z[f'edges_part{i}'])for i in (1,2)];C=[es(W)for W in z['cross_bank_edges']];nine=z['colouring9']
    assert set(J)==set(range(n)) and len(J)==len(nine)==m and all(J.count(w)==1 for w in (b,*probes,s))
    assert not P[0]&P[1]and len(E)==sum(map(len,P))
    assert E=={e(J[u],J[v])for W in P for u,v in W}
    X={e(J[u],J[v])for W in C for u,v in W}
    assert E==U|X and not U&X and len(X)in (0,1)
    for u,v in X:
        assert any(u in A and v in B or v in A and u in B for A,B in [D])
        assert J.count(u)==J.count(v)==1 and e(b,u)in U and e(b,v)in U
    for W in P:
        H=nx.Graph(sorted(W));H.add_nodes_from(range(m));ok,R0=nx.check_planarity(H);assert ok;R0.check_structure()
        assert set(nine)<=set(range(9))and all(nine[u]!=nine[v]for u,v in W)
    print(n,len(E),'exact ten;',m,list(map(len,P)),'physical proper nine;',len(X),'real cross edge')
if __name__=='__main__':
    for z in read(P/'small-two-collar-cross-lifts.json.gz.b64'):check(z)
