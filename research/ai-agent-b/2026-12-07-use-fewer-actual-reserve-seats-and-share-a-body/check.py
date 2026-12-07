import base64,gzip,itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(u,v):return tuple(sorted((u,v)))
def es(f):return {e(*p)for p in f}
def K(V):return {e(a,b)for a,b in it.combinations(V,2)}
def read(f):return json.loads(gzip.decompress(base64.b64decode(f.read_text())))

def drawing(z):
    q=z['target'];J=z['quotient_map'];n=z['n'];m=q['n'];E=es(q['edges']);W=[es(z[f'edges_part{i}'])for i in (1,2)];c=z['colouring9'];t=q['colouring10']
    assert set(J)==set(range(m))and len(J)==len(c)==n and len(t)==m and set(t)<=set(range(10))
    assert all(t[u]!=t[v]for u,v in E)and sum(map(len,W))==len(E) and not W[0]&W[1]
    assert E=={e(J[u],J[v])for Q in W for u,v in Q}
    assert set(c)<=set(range(9))
    for Q in W:
        G=nx.Graph(sorted(Q));G.add_nodes_from(range(n));ok,R=nx.check_planarity(G);assert ok;R.check_structure()
        assert all(c[u]!=c[v]for u,v in Q)
    return E,W,J,n,list(map(len,W))

def check_spine(z,prev):
    E,W,J,n,m=drawing(z);q=prev['literal']['target'];h=q['borrow'];p=q['private_triangle']
    assert E==es(q['edges'])and n==81 and m==[186,185]
    assert all(J.count(v)==1 for v in [h,*p,0,1,2])
    t=K([J.index(v)for v in [h,*p]]);assert any(t<=Q for Q in W)
    print('65/371, eighty-one physical labels, all six true K4 edges in one layer',m)

def check47(z,pre):
    E,W,J,n,M=drawing(z);q=z['target'];Z=pre['literal']['target'];A=pre['source65']if 'source65'in pre else pre['source']
    V=q['original_remaining'];f={u:i for i,u in enumerate(V)};H={e(f[u],f[v])for u,v in Z['edges']if u in f and v in f}
    assert E==H|es(q['insertions']) and len(V)==47 and len(E) in (262,267)
    X=q['right'];Y=q['guards'];g=q['borrow'];s=q['singleton'];assert len(X)==8 and len(Y)==2 and K(X)|K([s,*Y])<=E
    assert all(e(s,u)in E for u in X if u!=g) and all(J.count(u)==1 for u in [s,g,*Y])
    d={u:i for i,u in enumerate(pre['peeled_source']['retained'])}
    for p,R0 in zip(Y,q['reserves'],strict=True):
        B=next(T for T in A['modules']if f.get(d[T['p']])==p)
        S=B['chart'];D=es(S['edges']);I={u:f[d[v]]for u,v in B['map']}
        assert {I[u]for u in S['omit']}=={g,*R0} and I[19]==p
        assert {e(I[u],I[v])for u,v in D}<=E
        assert all(e(p,v)in E or all(e(r,v)in E for r in R0)for v in X if v!=g)
    assert len(set.union(*(es(v)for v in z['cross_bank_edges'])))==1
    print('47 original labels, exact ten, edges',len(E),'; physical',n,M)

def original32(z):
    D=es(z['edges']);F=es(z['frame']['edges']);U=F.copy();p=z['frame']['probes'];Rt=range(8);R0=[]
    assert len(D)==171 and z['n']==32 and K(Rt)|K(p)<=F
    for A in z['modules']:
        q=A['chart'];J=dict(A['map']);W=q['omit'];C=es(q['edges']);G={f for f in C if max(f)<11};Q=nx.Graph(sorted(G))
        V={u for u,k in Q.degree if k==10};U0=Q.subgraph(set(Q)-V)
        assert len(V)==6 and len(U0)==5 and nx.is_connected(U0) and all(d==2 for u,d in U0.degree)
        assert J[11]==A['p'] and {J[v]for v in W}==set(A['reserves'])
        assert C==G|{e(11,v)for v in set(range(11))-set(W)}
        assert all(e(A['p'],x)in F or all(e(r,x)in F for r in A['reserves'])for x in Rt)
        U|={e(J[u],J[v])for u,v in C};R0.append(set(J.values())-set(range(z['frame']['n'])))
    assert D==U
    return D,R0
def check31(z,pre):
    D,R=original32(pre);U,W,J,n,M=drawing(z);q=z['target'];f=q['homomorphism'];a,b=q['merged_roles']
    assert len(f)==32 and set(f)==set(range(31)) and f[a]==f[b] and e(a,b)not in D
    assert all(f[u]!=f[v]for u,v in D)and U=={e(f[u],f[v])for u,v in D}
    c=z['actual_genuine_shared_vertex'];g=nx.Graph(set.union(*W));assert J[c]==f[a]
    assert all(any(J[u]!=f[a]and J[u]in {f[v]for v in A}for u in g[c])for A in R)
    assert set(z['real_probes'])=={f[p]for p in pre['frame']['probes']if J.count(f[p])==1}
    print('31 original labels share one real body vertex, edges',len(U),'; physical',n,M)

if __name__=='__main__':
    d=read(P/'three-real-coalescence-results.json.gz.b64')
    prev=read(P.parent/'2026-12-07-draw-a-literal-tetrahedron-across-roomy-banks'/'roomy-real-K4-and-31-control.json.gz.b64')
    check_spine(d['spine'],prev)
    for x in d['roomy']:check47(x,prev)
    for x in d['both']:check31(x,d['source32'])
