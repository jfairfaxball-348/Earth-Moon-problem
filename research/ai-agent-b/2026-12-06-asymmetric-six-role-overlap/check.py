"""Independent page and port check for an asymmetric bank overlap."""
import collections,gzip,itertools,json
from pathlib import Path
import networkx as nx
from overlap import edge,adj,nine_core_size,rotations
from graft import whole_faces
from port_relations import relation,all_partitions
def cycle(V):return {edge(u,v) for u,v in zip(V,V[1:]+V[:1])}
def main():
    p=Path(__file__).with_name('control.json.gz');z=json.loads(gzip.decompress(p.read_bytes()))
    A=[]
    for side in ('host','guest'):
        q=z[side];n=q['n'];P=[{tuple(e) for e in q[f'edges_part{k}']} for k in (1,2)]
        assert not(P[0]&P[1]) and all(nx.check_planarity(nx.Graph(sorted(W)))[0] for W in P)
        for j in (0,1):
            E=P[j];D={tuple(e) for e in z[side+'_deleted'][j]};C=cycle(tuple(z[side+'_faces'][j]))
            assert D<=E
            faces=[cycle(V) for V in whole_faces(n,E)]
            if D:
                J=[F for F in faces if D&F];K=collections.Counter(e for F in J for e in F)
                assert {e for e,x in K.items() if x==1}==C and {e for e,x in K.items() if x==2}==D
            else:assert C in faces
            P[j]-=D
        U=tuple(z[side+'_ports']);b=U[0];F0,F1=[tuple(W) for W in z[side+'_faces']]
        assert b not in F0 and b in F1 and set(U[1:])<=set(F0) and set(U)<=set(F1)
        if side=='guest':assert b==q['isolated'] and not any(b in e for e in P[0])
        D0={u:i for i,u in enumerate(U)}
        F0r=tuple(D0[u] for u in F0 if u in D0)
        F1r=tuple(D0[u] for u in F1 if u in D0)
        A.append((n,P,U,min(rotations(F0r)),min(rotations(F1r))))
    n,E,U,A0,A1=A[0];m,G,V,B0,B1=A[1]
    assert (A0,A1)==(B0,B1) and len(U)==len(V)==6
    h=dict(zip(V,U));N=n
    for u in range(m):
        if u not in h:h[u]=N;N+=1
    Q=[E[j]|{edge(h[u],h[v]) for u,v in G[j]} for j in (0,1)];Q[1]-=Q[0]
    assert Q==[{tuple(e) for e in z[f'edges_part{i}']} for i in (1,2)] and N==z['n']
    U0=Q[0]|Q[1];c=z['colouring9']
    assert all(nx.check_planarity(nx.Graph(sorted(W)))[0] for W in Q)
    assert all(c[u]!=c[v] for u,v in U0) and nine_core_size(adj(N,U0))==z['nine_core']
    print('verified',N,len(U0),*(len(W) for W in Q),'9-core',z['nine_core'])
    C=[];J=[]
    for n0,P0,W,*_ in A:
        E0=P0[0]|P0[1];R,exact=relation(n0,E0,W);assert exact
        F={(i,j) for i,j in itertools.combinations(range(len(W)),2) if edge(W[i],W[j]) in E0}
        assert len(R)==len(all_partitions(len(W),F))
        C.append(set(R));J.append(F)
    print('port signatures',len(C[0]),len(C[1]),'common',len(C[0]&C[1]))
    assert len(C[0]&C[1])==len(all_partitions(len(U),J[0]|J[1]))==6
if __name__=='__main__':main()
