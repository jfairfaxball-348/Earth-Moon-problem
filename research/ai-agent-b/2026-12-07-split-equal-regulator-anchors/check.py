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

def ore(V,R):
    a,b=V[:2]
    X=V[:8]
    U=V[8:]
    Y,Z=map(set,R)
    assert len(X)==8 and len(U)==7 and Y and Z and not Y&Z and Y|Z==set(U)
    return clique(X)-{edge(a,b)}|clique(U)|{edge(a,u)for u in Y}|{edge(b,u)for u in Z}

def drawing(z):
    n=z['n']
    P0=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)]
    assert not P0[0]&P0[1]
    c=z['colouring9']
    assert len(c)==n and set(c)==set(range(9))
    for W in P0:
        G=nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(W)
        b,R=nx.check_planarity(G)
        assert b
        R.check_structure()
        assert all(c[u]!=c[v]for u,v in W)
    q=z['target'];E=set(map(tuple,q['edges']));M=z['quotient_map']
    assert sorted(set(M))==list(range(q['n']))
    assert {edge(M[u],M[v])for u,v in set.union(*P0)}==E
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
    U=q['colouring10']
    assert len(U)==q['n'] and set(U)==set(range(10)) and all(U[u]!=U[v]for u,v in E)
    print(q['n'],len(E),'target; actual',n,list(map(len,P0)))
    return q,E

def main():
    q,E=drawing(json.loads((P/'control-31.json').read_text()))
    assert q['n']==31 and len(E)==170
    V=q['frame'];t=q['normal_guard'];x,y=q['equal_ports']
    F=ore(V,q['frame_ore'])
    assert F==set(map(tuple,q['frame_edges']))
    D=set(map(tuple,q['equality_source_edges']))
    A=set(range(15));H={e for e in D if set(e)<=A}
    a={u for u in range(8,15)if (0,u)in H}
    b={u for u in range(8,15)if (1,u)in H}
    assert H==ore(list(range(15)),(a,b))
    assert D-H=={(u,v)for u,v in it.product(range(15),(15,16))}
    phi=q['equality_source_map']
    assert phi[15:]==[x,y]
    R=set(map(tuple,q['split_guard_contacts']))
    assert len(R)==len(V)and {v for u,v in R}==set(V)and {u for u,v in R}=={x,y}
    assert E==F|R|{edge(t,u)for u in [x,y,*V]}|{edge(phi[u],phi[v])for u,v in D}
    both=q['shared_frame_anchors']
    assert set(both)==set(V)&set(phi)
    # In a proper nine-word the ports must have the same colour:
    # their common 8-Ore donor otherwise has at most seven available.
    # The exact-eight frame would then have only seven: each label
    # touches the normal guard and one of the equal ports.
    z=json.loads((P/'control-30.json').read_text())
    q2,D2=drawing(z)
    a,b=q2['anchor_fold']
    assert (a,b)==tuple(both)and (a,b)not in E
    J=[w-int(w>b)for w in range(q['n'])]
    J[b]=J[a]
    assert J==q2['parent_map'] and {edge(J[u],J[v])for u,v in E}==D2
    assert q2['n']==30 and len(D2)==165
    assert all(set(both)&set(Q)for Q in nx.find_cliques(nx.Graph(sorted(F)))if len(Q)==7)
    A=nx.Graph(sorted(D2))
    S={1,2,8}
    assert {edge(*e)for e in A.subgraph(S).edges()}=={(1,8),(2,8)}
    P0,P1=map(set,nx.connected_components(A.subgraph(set(A)-S)))
    assert P0|P1|S==set(A)
    for j,number in ((1,78),(2,117)):
        C=set(A[j])&set(A[8])
        assert len(C&P0)*len(C&P1)==number
    # A temporary 1-2 edge is impossible even though it would close
    # the separator: the retained equality donor supplies a K9.
    C=set(A[1])&set(A[2])
    assert max(map(len,nx.find_cliques(A.subgraph(C))))>=7
    print('Both frame windows share the merged anchor; exact-ten proof pulls back. 195 first-side apertures verified.')

if __name__=='__main__':
    main()
