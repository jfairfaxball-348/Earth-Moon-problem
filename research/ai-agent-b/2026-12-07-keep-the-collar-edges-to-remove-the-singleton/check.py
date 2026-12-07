"""Independent colour proof when both original probe–borrow collars are real edges."""
import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(u,v):return tuple(sorted((u,v)))
def es(V):return {e(*f)for f in V}
def K(V):return {e(a,b)for a,b in it.combinations(V,2)}
def read(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))
def nine_body(D,n):
    Q={f for f in D if max(f)<11}
    if n==19:Q.add((0,2))
    G=nx.Graph(sorted(Q));S={v for v,d in G.degree if d==10};T=G.subgraph(set(G)-S)
    assert len(S)==6 and len(T)==5 and nx.is_connected(T)and all(d==2 for v,d in T.degree)
    if n==19:assert D==(Q-{(0,2)})|(K([0,*range(11,19)])-{(0,11)})|{(2,11)}
    else:assert n==11 and D==Q
def display(z):
    q=z['target'];n=q['n'];Y=es(q['edges']);J=z['quotient_map'];m=z['n'];t=q['colouring10'];c=z['colouring9'];P=[es(z[f'edges_part{i}'])for i in (1,2)]
    g=q['borrow'];p=q['protected'];R=q['right']
    assert len(set(p))==2 and len(R)==len(set(R))==8 and g in R and set(p).isdisjoint(R)
    assert K(R)|K(p)|{e(g,u)for u in p}<=Y
    assert all(J.count(v)==1 for v in p+[g])
    assert len(J)==len(c)==m and set(J)==set(range(n)) and len(t)==n and set(t)<=set(range(10))
    assert not P[0]&P[1]and sum(map(len,P))==len(Y) and Y=={e(J[u],J[v])for W in P for u,v in W}
    assert all(t[u]!=t[v]for u,v in Y)and set(c)<=set(range(9))
    for W in P:
        G=nx.Graph(sorted(W));G.add_nodes_from(range(m));b,Q=nx.check_planarity(G);assert b;Q.check_structure()
        assert all(c[u]!=c[v]for u,v in W)
    return Y,P,J,m

def check_direct(z,data):
    Y,P,J,m=display(z);q=z['target'];D=q['parent_target'];H=es(D['edges']);s=D['singleton'];L=q['retained'];J0={u:i for i,u in enumerate(L)}
    assert L==[v for v in range(D['n'])if v!=s] and q['protected']==[J0[v]for v in D['guards']]
    assert Y=={e(J0[u],J0[v])for u,v in H if u in J0 and v in J0}|es(q['actual_collar_edges'])
    A=data['source'];K0={u:i for i,u in enumerate(data['peeled_source']['retained'])};M={u:i for i,u in enumerate(D['original_remaining'])}
    for p,R0 in zip(q['protected'],q['reserves'],strict=True):
        m0=p
        B=next(H for H in A['modules']if M.get(K0[H['p']])in J0 and J0[M[K0[H['p']]]]==m0)
        S=B['chart'];n=S['n'];E=es(S['edges']);D0={f for f in E if max(f)<n-1};nine_body(D0,n-1)
        I={u:J0[M[K0[v]]]for u,v in B['map']}
        assert {I[v]for v in S['omit']}=={q['borrow'],*R0}
        assert E==D0|{e(n-1,u)for u in set(range(n-1))-set(S['omit'])}
        assert {e(I[u],I[v])for u,v in E}<=Y
        assert all(e(p,r)in Y or all(e(v,r)in Y for v in R0)for r in q['right'])
    assert len(q['protected'])==2 and len(Y) in (255,260)
    assert len(set.union(*(es(U)for U in z['cross_bank_edges'])))==1
    print('no borrowed escape: exact',q['n'],len(Y),'; physical',len(J),list(map(len,P)))

def check_mixed(z):
    Y,P,J,m=display(z);q=z['target'];r=q['right'];g=q['borrow'];W=es(q['frame_edges']);U=W.copy()
    K0={e(g,p)for p in q['protected']};assert K0<=W
    for H,p,R in zip(q['tiles'],q['protected'],[x['reserves']for x in q['tiles']],strict=True):
        n=H['local_n'];A=es(H['edges']);D={f for f in A if max(f)<n-1};nine_body(D,n-1)
        I=H['local_to_original'];assert len(I)==len(set(I))==n and {I[u]for u in H['omit']}=={g,*R}and I[n-1]==p
        assert A==D|{e(n-1,u)for u in set(range(n-1))-set(H['omit'])}
        U|={e(I[a],I[b])for a,b in A}
        assert all(e(p,r0)in W or all(e(u,r0)in W for u in R)for r0 in r)
    assert U==Y
    if q['n']==30 and len(Y)==167:
        G=nx.Graph(Y);F=set(q['frame']);shores=[set(A)-F for A in q['maps']]
        assert len(shores)==2 and shores[0].isdisjoint(shores[1]) and not any(e(u,v)in Y for u,v in it.product(*shores))
        B=[{v for u in A for v in G[u]}-A for A in shores]
        assert all(S<=F and len(S)==5 and set(G)-S-A for A,S in zip(shores,B,strict=True))
        assert B[0]&B[1]=={g}
        for h,S in zip(q['protected'],B,strict=True):
            assert set(G[h])&S=={g}
        assert len(Y)==6*q['n']-13
    print('mixed real collar sizes',q['row_sizes'],'exact',q['n'],len(Y),'; physical',len(J),list(map(len,P)))

if __name__=='__main__':
    x=read(P/'real-two-collar-results.json.gz.b64')
    r=read(P.parent/'2026-12-07-draw-a-literal-tetrahedron-across-roomy-banks'/'roomy-real-K4-and-31-control.json.gz.b64')
    for a in x['direct']:check_direct(a,r)
    for a in x['mixed']:check_mixed(a)
