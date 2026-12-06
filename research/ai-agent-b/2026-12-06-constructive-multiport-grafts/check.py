"""Reconstruct the glued graph and check its literal geometry and palettes."""
import itertools,json
from pathlib import Path
import networkx as nx
from graft import rotations
from tunnel import edge,adj,nine_core_size
from port_relations import relation,all_partitions

def check_pages(n,P):
    assert not(P[0]&P[1])
    for E in P:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
        assert nx.check_planarity(G)[0]

def main():
    z=json.loads(Path(__file__).with_name('case.json').read_text());n=z['n'];W=[];R=[]
    for s in ('left','right'):
        q=z[s+'_parent'];m=q['n'];F=[{tuple(e) for e in q[f'edges_part{j}']} for j in (1,2)]
        check_pages(m,F)
        assert len(q['colouring9'])==m and all(q['colouring9'][u]!=q['colouring9'][v] for st in F for u,v in st)
        deletion=[{tuple(e) for e in q} for q in z[s+'_deleted']]
        assert all(q<=w for q,w in zip(deletion,F))
        U=z[s+'_ports'];assert len(U)==len(set(U)) and len(U)>=4
        P=[w-q for w,q in zip(F,deletion)];check_pages(m,P)
        W.append((m,P))
        exact,closed=relation(m,P[0]|P[1],U)
        direct={(i,j) for i,j in itertools.combinations(range(len(U)),2) if edge(U[i],U[j]) in P[0]|P[1]}
        print(s,'exact' if closed else 'partial',len(exact),'of',len(all_partitions(len(U),direct)),'direct patterns')
        R.append(exact)
    n0,A=W[0];n1,B=W[1]
    T=dict(zip(z['right_ports'],z['left_ports']))
    for j in (0,1):
        L=tuple(u for u in z['left_boundaries'][j] if u in T.values())
        P=tuple(T[v] for v in z['right_boundaries'][j] if v in T)
        assert L in set(rotations(P))
    k=n0
    for u in range(n1):
        if u not in T:T[u]=k;k+=1
    assert n==k
    P=[U|{edge(T[u],T[v]) for u,v in V} for U,V in zip(A,B)]
    P[1]-=P[0]
    assert P==[{tuple(e) for e in z[f'edges_part{j}']} for j in (1,2)]
    check_pages(n,P);E=P[0]|P[1];c=z['colouring9']
    assert all(c[u]!=c[v] for u,v in E)
    assert nine_core_size(adj(n,E))==z['nine_core']
    print('literal graft',n,len(E),'core',z['nine_core'],'shared patterns',len(set(R[0])&set(R[1])))
if __name__=='__main__':main()
