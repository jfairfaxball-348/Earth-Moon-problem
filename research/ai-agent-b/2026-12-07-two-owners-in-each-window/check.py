import itertools as it
import json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent

def edge(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(S):
    return set(it.combinations(sorted(S),2))

def cycle(L):
    return {edge(u,L[i-1])for i,u in enumerate(L)}

def plane(n,E):
    G=nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from(E)
    b,A=nx.check_planarity(G)
    assert b
    A.check_structure()

def prior():
    for s in ('two-owner-42.json','two-owner-49.json'):
        q=json.loads((P.parent/'2026-12-07-backbone-apertures-and-ore-windows'/s).read_text())['target']
        H=set(q['donor'])
        E=set(map(tuple,q['edges']))
        F={e for e in E if not set(e)&H}
        for r,x in zip(q['regulators'],q['centres'],strict=True):
            assert max(map(len,nx.find_cliques(nx.Graph(sorted(F|{edge(r,x)})))))==9

def check(f):
    z=json.loads(f.read_text())
    q=z['target']
    n=q['n']
    E=set(map(tuple,q['edges']))
    F=q['frame']
    H=q['donor']
    S=q['regulators']
    W=q['owner_windows']
    assert len(W)==2 and S==[0,1] and len(H)==11
    assert len({x for Q in W for r,x in Q})==4 and all([r for r,x in Q]==[0,1]for Q in W)
    X=clique(range(8))
    m=8
    for a in q['frame_trace']:
        x,y=a['removed']
        J=a['fresh']
        U,V=map(set,a['parts'])
        assert J==list(range(m,m+7)) and U|V==set(J) and not U&V and min(len(U),len(V))>=2
        X.remove(edge(x,y))
        X|=clique(J)|{edge(x,u)for u in U}|{edge(y,v)for v in V}
        m+=7
    assert m==len(F)
    if q['frame_extra_edge']:
        a,b=q['frame_extra_edge']
        X.add(edge(F.index(a),F.index(b)))
    X={edge(F[u],F[v])for u,v in X}
    missing={edge(u,v)for Q in W for u,v in Q}
    B=X|{tuple(S)}|({edge(u,v)for u,v in it.product(S,F)}-missing)
    assert B=={f for f in E if not set(f)&set(H)}
    assert len(B)==q['backbone_edges']
    for r in S:
        assert max(map(len,nx.find_cliques(nx.Graph(sorted(B|{e for e in missing if r in e})))))<9
    for Q in W:
        U={edge(*e)for e in Q}
        assert max(map(len,nx.find_cliques(nx.Graph(sorted(B|U)))))>=9
        for f0 in U:
            assert max(map(len,nx.find_cliques(nx.Graph(sorted(B|{f0})))))<9
    completed=nx.Graph(sorted(B|missing))
    for C in nx.find_cliques(completed):
        for U in it.combinations(sorted(C),9):
            D=clique(U)&missing
            assert any(not set(u)&set(v)for u,v in it.combinations(D,2))
    A=clique(H[5:])|cycle(H[:5])|{edge(u,v)for u,v in it.product(H[:5],H[5:])}
    for r,V in enumerate(q['visible']):
        assert len(V)==4 and set(V)<=set(H)
        A|={edge(r,v)for v in set(H)-set(V)}
        A|={edge(x,v)for Q in W for s,x in Q if r==s for v in V}
    assert E==A|B and len(E)<=6*n-12
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
    m=z['n']
    P0=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    assert not P0[0]&P0[1]and len(set.union(*P0))==len(E)
    c=z['colouring9']
    M=z['quotient_map']
    assert len(c)==m and set(c)==set(range(9))and {edge(M[u],M[v])for u,v in set.union(*P0)}==E
    for L in P0:
        plane(m,L)
        assert all(c[u]!=c[v]for u,v in L)
    t=q['colouring10']
    assert len(t)==n and set(t)==set(range(10))and all(t[u]!=t[v]for u,v in E)
    print(f.name,m,list(map(len,P0)),'exact ten',n,len(E),'two matched windows.')

if __name__=='__main__':
    prior()
    for f in sorted(P.glob('control-*.json')):
        check(f)
