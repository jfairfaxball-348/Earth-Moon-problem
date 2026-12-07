import itertools as it
import json
from pathlib import Path
import networkx as nx
from check import edge,clique,circle,plane

P=Path(__file__).resolve().parent
def check(f):
    z=json.loads(f.read_text())
    q=z['target']
    E=set(map(tuple,q['edges']))
    d=q['donor']
    R=q['regulators']
    F=q['frame']
    A,B=q['centres']
    assert len(d)==11 and R==[0,1] and A in F and B in F
    assert len(set(F)|set(R)|set(d))==q['n']
    J=clique(range(8))
    W=list(range(8))
    for t in q['frame_trace']:
        x,y=t['removed']
        Q=t['fresh']
        X,Y=map(set,t['parts'])
        assert Q==list(range(len(W),len(W)+7))and X and Y and X|Y==set(Q)and not X&Y
        J.remove(edge(x,y))
        J|=clique(Q)|{edge(x,u)for u in X}|{edge(y,u)for u in Y}
        W+=Q
    assert len(W)==len(F)
    J={edge(F[x],F[y])for x,y in J}
    g=nx.Graph(sorted(J))
    assert max(map(len,nx.find_cliques(g)))==7
    assert all({A,B}&set(U)for U in nx.find_cliques(g)if len(U)==7)
    if q['frame_extra_edge']:
        assert set(q['frame_extra_edge'])=={A,B}
        J.add(edge(A,B))
    J|={(0,1)}|{edge(r,x)for r,x in it.product(R,F)if (r,x)not in [(0,A),(1,B)]}
    assert len(J)==q['backbone_edges']
    V0,V1=map(set,q['visible'])
    H=set(d)
    assert V0<=H and V1<=H and len(V0)==len(V1)==4
    Q=clique(d[5:])|circle(d[:5])|{edge(x,y)for x,y in it.product(d[:5],d[5:])}
    Q|={edge(A,x)for x in V0}|{edge(0,x)for x in H-V0}|{edge(B,x)for x in V1}|{edge(1,x)for x in H-V1}
    assert E==J|Q
    assert len(E)<=6*q['n']-12 and max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
    N=q['backbone_order']
    assert N==len(F)+2
    # Completing both missing regulator spokes would give a literal
    # K9 in the backbone. A full drawing must route both donor paths
    # on one page, where the paths cannot be internally disjoint.
    J0=nx.Graph(sorted(J|{edge(0,A),edge(1,B)}))
    assert max(map(len,nx.find_cliques(J0)))>=9
    t=q['colouring10']
    assert len(t)==q['n'] and set(t)==set(range(10))and all(t[u]!=t[v]for u,v in E)
    n=z['n']
    M=z['quotient_map']
    c=z['colouring9']
    P0=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    assert len(c)==n and set(c)==set(range(9)) and not P0[0]&P0[1]
    assert {edge(M[u],M[v])for u,v in set.union(*P0)}==E
    for W in P0:
        plane(n,W)
        assert all(c[u]!=c[v]for u,v in W)
    print(f.name,n,list(map(len,P0)),'exact ten',q['n'],len(E))

if __name__=='__main__':
    for f in sorted(P.glob('two-owner-*.json')):
        check(f)
