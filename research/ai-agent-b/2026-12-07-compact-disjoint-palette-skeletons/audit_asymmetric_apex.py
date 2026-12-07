"""Independent replay of actual A pages and sparse-frame palette exchange."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(V):return set(it.combinations(sorted(V),2))

def planarity(P,n):
    assert not P[0]&P[1]
    for W in P:
        assert all(0<=u<v<n for u,v in W)
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(W))
        b,R=nx.check_planarity(G);assert b;R.check_structure()

def color(C,k,n,E):
    assert len(C)==n and set(C)<=set(range(k)) and all(C[u]!=C[v]for u,v in E)

def H11(E,h):
    G=nx.Graph(sorted(E));assert len(G)==11 and len(E)==50
    K={u for u,d in G.degree if d==10};C=set(G)-K
    assert len(K)==6 and h in K and len(C)==5
    assert nx.is_connected(G.subgraph(C)) and all(G.subgraph(C).degree(u)==2 for u in C)
    return set(G)

def check(z):
    q=z['target'];E=set(map(tuple,q['edges']));n=q['n'];M=z['quotient_map']
    P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)];planarity(P,z['n'])
    color(z['colouring9'],9,z['n'],set.union(*P));assert set(M)==set(range(n)) and len(M)==z['n']
    assert {e(M[u],M[v])for W in P for u,v in W}==E
    A=q['actual_A_donor'];h=q['apex'];g=q['regulator'];r=A['n']
    assert h==A['apex'] and r==20 and g==n-1
    Q=[set(map(tuple,W))for W in A['pages']];planarity(Q,r)
    U=set.union(*Q);color(A['nine'],9,r,U);assert M[:r]==list(range(r)) and all(Q[j]<=P[j]for j in (0,1))
    W=set(map(tuple,A['wing']));D=set(map(tuple,A['fresh']));x,y=A['ends']
    assert W|D==U and W&D<={e(h,x),e(h,y)} and e(x,y)not in U
    assert {u for f in W for u in f}&{u for f in D for u in f}=={h,x,y}
    K=H11(W|{e(x,y)},h)
    J=H11({e(x if u==y else u,x if v==y else v)for u,v in D},h)
    assert K&J=={h,x} and all(e(h,u)in U for u in range(r)if u!=h)
    fx={v if u==x else u for u,v in D if x in (u,v)}-{h}
    fy={v if u==y else u for u,v in D if y in (u,v)}-{h}
    assert not fx&fy and fx|fy<=(J-{h,x})
    if 'literal_prefix' in q:assert M[:len(q['literal_prefix'])]==q['literal_prefix']
    if 'literal_guard_M' in q:
        v=q['literal_guard_M'];assert v==r and M[v]==g
        J=[set(map(tuple,q[x]))for x in ('literal_seed_pages','literal_seed_second')]
        assert all(J[j]<=P[j]for j in (0,1))
        assert {u for X in J for u,w in X if w==v}==set(range(r))-set(q['bag'])
    D0=set(range(r))-{h}
    B=set(q['bag']);C=set(q['indirect_centers']);F=clique(range(r,r+8));t=r+8
    assert B and B<=D0 and len(C)==2
    for S in q['ore_trace']:
        u,v=S['removed'];V=set(S['fresh']);L=set(S['first'])
        assert V==set(range(t,t+7)) and L and L<V
        F.remove(e(u,v));F|=clique(V)|{e(u,w)for w in L}|{e(v,w)for w in V-L};t+=7
    assert t==g and C<=set(range(r,t))
    extra=set(map(tuple,q['extra_crossings']));assert all(u in D0 and v in range(r,t)for u,v in extra)
    G=U|F|{e(h,u)for u in set(range(r,t))|{g}}|{e(g,u)for u in (D0-B)|(set(range(r,t))-C)}|{e(u,v)for u,v in it.product(C,B)}
    assert not extra&G and G|extra==E
    color(q['colouring10'],10,n,E)
    return(n,len(E)),(z['n'],list(map(len,P))),len(B),len(q['ore_trace'])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,*check(json.loads(f.read_text())))
