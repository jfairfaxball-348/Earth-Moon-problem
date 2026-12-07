"""Check the path replay for the covered compact overlap targets."""
import base64,gzip,itertools as it,json,runpy
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
source=P.parent/'2026-12-07-draw-the-seven-palette-and-share-a-real-donor-corner'
helpers=runpy.run_path(str(source/'check.py'))
es,e,cli,palette,row=map(helpers.get,('es','edge','cli','palette','row_nine'))
def closure(z):
    q=z['target'];p=q['parent'];E=es(q['edges']);M=q['homomorphism'];x=q['shared']
    assert E=={e(M[v],M[w])for v,w in palette(p)}
    assert len(p['donors'])==2
    ps=[M[v]for v in p['probes']];assert e(*ps)in E
    D=[]; vertices=[];holes=[]
    for d,L in zip(p['donors'],p['maps'],strict=True):
        F=es(d['edges']);S={g for g in F if max(g)<11};row(S,11)
        U=nx.Graph(sorted(S));assert len(L)==12 and len(set(M[u]for u in L))==12 and len(F)==59
        assert F==S|{e(11,i)for i in set(range(11))-set(d['omit'])}
        assert sorted(U.degree[v]for v in d['omit'])==[8,10]
        vertices.append({M[u]for u in L});D.append(F);holes.append({M[L[u]] for u in d['omit']})
    assert vertices[0]&vertices[1]=={x}
    i=next(j for j,H in enumerate(holes)if x in H)
    L=p['maps'][i];rev={M[u]:v for v,u in enumerate(L)};v=rev[x]
    assert ps[i]!=x and v!=11 and (v,11)not in D[i]
    F=D[i]|{e(11,v)};G=nx.Graph(F);K={u for u,d in G.degree if d==11}
    if G.degree[v]==11:
        # The added edge leaves one missing rim contact, yielding a literal K9.
        assert any(len(A)==9 for A in nx.find_cliques(G));reason='K9'
    else:
        # The added edge leaves one missing bank edge, the older saturated proof.
        assert len(K)==5; V=set(range(12))-K
        a,b=next((u,w)for u,w in it.combinations(sorted(V),2)if (u,w)not in F and G.degree[u]==G.degree[w]==10)
        C=V-{a,b};H=G.subgraph(C)
        assert len(C)==5 and nx.is_connected(H)and all(d==2 for _,d in H.degree)
        assert F==es(H.edges)|(cli(K|{a,b})-{(a,b)})|{e(u,w)for u,w in it.product(C,K|{a,b})}
        reason='saturated 12/60 core'
    print('native split ruled out',q['n'],len(E),'shared slot',x,'via',reason)
    # Both sheets on the foreign 12/59-body have >=29 edges, more than
    # the disconnected planar maximum 27. Follow p_i -- p_j and a path to x
    # in the layer of the probe edge, then contract that external path.
if __name__=='__main__':
    D=json.loads(gzip.decompress(base64.b64decode((source/'nonclique-palette.json.gz.b64').read_text())))
    for z in D['overlap']:closure(z)

    from_tables=json.loads(gzip.decompress(base64.b64decode((P/'transplant-and-fork.json.gz.b64').read_text())))
    for z,first,compact in from_tables['transplants']:
        q=z['target'];E=es(q['edges']);J,W,Y=helpers['draw'](z,E)
        n=q['n'];right=set(range(10));helpers['join_pentagon'](E,right,5)
        helpers['colour'](n,E,q['colouring10'],10)
        F=es(first['edges']);A={int(u):v for u,v in q['p_map'].items()}
        assert A[11]==10 and A[12]==0 and {e(A[u],A[v])for u,v in F}<=E
        row({f for f in F if max(f)<11},11)
        R={A[u]for u in first['omit']};U={A[u]for u in range(11)}
        assert all(e(10,v)in E for v in U-R)
        assert all(e(10,v)in E or all(e(r,v)in E for r in R)for v in right)
        assert all(J.count(v)==1 for v in R|{10,11})
        H={int(u):v for u,v in q['q_map'].items()}
        if H:
            assert H[0]==11
            X=es(x for W0 in compact['pages']for x in W0)
            helpers['join_pentagon'](X,range(1,12),6)
            assert {e(H[u],H[v])for u,v in X}<=E
            R2={H[u]for u in compact['residuals']};V={H[u]for u in range(1,12)}
            assert all(e(11,v)in E for v in V-R2)
            assert all(e(11,v)in E or all(e(r,v)in E for r in R2)for v in right)
        else:
            R2=set();assert all(e(11,v)in E for v in right)
        assert {u for u in J if J.count(u)>1}<=R2
        assert e(10,11)in E
        print('A first fan and compact second chart',n,len(E),'physical',len(J),list(map(len,W)))
    S=from_tables['fork']; U=set(range(7,11));D=(cli((0,1,2,3))-{(0,3)})|(cli((0,4,5,6))-{(0,6)})|{(3,6)}
    Y=es(S['edges']);assert Y==D|cli(U)|{e(u,v)for u,v in it.product(U,range(7))}
    # In a three-word each diamond's missing tips agree, so the final
    # tip edge forbids three colours. The word below supplies four.
    helpers['colour'](11,Y,[0,1,2,0,1,2,3,4,5,6,7],8)
    for A,B in S['drawings']:
        A,B=es(A),es(B);helpers['sheets'](11,A,B);assert A|B==Y
    print('less-saturated exact-eight fork',11,len(Y),'two-page drawings',len(S['drawings']))
