import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(u,v):return tuple(sorted((u,v)))
def es(f):return {e(*a)for a in f}
def K(T):return {e(u,v)for u,v in it.combinations(T,2)}
def read(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))
def exactQ(D):
    Q={f for f in D if max(f)<11}|{(0,2)}
    G=nx.Graph(sorted(Q));V={v for v,k in G.degree if k==10};W=G.subgraph(set(G)-V)
    assert len(V)==6 and len(W)==5 and nx.is_connected(W) and all(k==2 for v,k in W.degree)
    assert D==(Q-{(0,2)})|(K([0,*range(11,19)])-{(0,11)})|{(2,11)}
def check(z):
    a=z['source'];c=z['peeled_source'];b=z['literal'];q=b['target'];n=q['n'];E=es(q['edges']);F=set.union(*(es(W)for W in a['frame']['pages']))
    V=list(range(5,13));L=[];R=a['borrow'];U=F.copy();O=c['retained'];M={v:i for i,v in enumerate(O)}
    assert set(range(67))-set(O)=={3,4} and len(O)==n==65 and K(V)<=F and len(F)==84
    regions=[];bounds=[]
    for H in a['modules']:
        p=H['p'];L.append(p);r=H['reserves'];I=dict(H['map']);S=H['chart'];A=es(S['edges']);D={f for f in A if max(f)<19};B=set(S['omit'])
        exactQ(D);assert len(D)==85 and len(A)==97 and len(B)==7 and len(r)==6
        assert len(set(I.values()))==len(I)==20 and I[19]==p and {I[u]for u in B}=={R,*r}
        assert A==D|{e(19,u)for u in set(range(19))-B}
        assert all(e(p,v)in F or all(e(u,v)in F for u in r)for v in V if v!=R)
        U|={e(I[u],I[v])for u,v in A};regions.append({M[u]for u in set(I.values())-set(range(a['frame']['n']))})
        bounds.append({M[p],M[R],*[M[x]for x in r]})
    assert len(set(L))==3 and set(L)=={0,1,2} and K(L)<=F and U==es(a['edges'])
    H={e(M[u],M[v])for u,v in U if u in M and v in M};p=q['private_triangle'];g=M[R]
    assert H==es(c['edges']) and E==H|K(p) and len(H)==368 and len(E)==371
    assert all(sum(v in S for v in p)==1 for S in regions) and all(e(g,v)in H for v in p)
    Q=nx.Graph(E)
    for S,F0 in zip(regions,bounds,strict=True):
        B={v for u in S for v in Q[u]}-S
        out=set(p)-S;Y={g,*out}
        assert Y<=B and K(Y)<=E and any(K(T)<=E for T in it.combinations(F0&B,3))
    T=q['colouring10'];J=b['quotient_map'];P0=[es(b[f'edges_part{i}'])for i in (1,2)];D0=b['colouring9']
    assert len(T)==n and set(T)<=set(range(10)) and all(T[u]!=T[v]for u,v in E)
    assert set(J)==set(range(n)) and len(J)==len(D0)==b['n'] and not P0[0]&P0[1]
    assert sum(map(len,P0))==len(E) and E=={e(J[u],J[v])for W in P0 for u,v in W}
    h=b['physical_guard'];j=b['physical_corners'];assert J[h]==g and set(J[v]for v in j)==set(p)
    assert all(J.count(M[v])==1 for v in [R,*L]) and all(J.count(v)==1 for v in p)
    assert any(K([h,*j])<=W for W in P0)
    for W in P0:
        G=nx.Graph(sorted(W));G.add_nodes_from(range(len(J)));ok,R0=nx.check_planarity(G);assert ok;R0.check_structure()
        assert set(D0)<=set(range(9)) and all(D0[a]!=D0[b]for a,b in W)
    s=z['linked_saturated31'];E0=es(s['edges']);N=s['parent_original_labels'];U={v:i for i,v in enumerate(N)};X=nx.Graph(E0)
    assert s['n']==31 and len(E0)==6*31-12
    f=e(U[22],U[26]);assert f in E0 and len(set(X[f[0]])&set(X[f[1]]))==1
    print('exact 65/371, full proper-nine',len(J),list(map(len,P0)),'with one-page original K4')
    print('linked saturated 31 core has a one-triangle edge; its 33-label supergraph is closed')
if __name__=='__main__':check(read(P/'roomy-real-K4-and-31-control.json.gz.b64'))
