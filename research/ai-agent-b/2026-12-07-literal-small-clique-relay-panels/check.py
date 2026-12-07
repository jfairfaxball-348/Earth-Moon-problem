import itertools as it
import json
from pathlib import Path

import networkx as nx

P=Path(__file__).resolve().parent

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def main():
    for f in sorted(P.glob('control-*.json')):
        z=json.loads(f.read_text());n=z['n'];q=z['local']
        A=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
        assert not A[0]&A[1]
        W=set.union(*A);C=z['colouring8']
        assert len(C)==n and set(C)==set(range(8)) and all(C[u]!=C[v]for u,v in W)
        k=n-2;p,r=k,k+1;S=set(range(k))
        if q['kind']=='root':
            assert k==8
            F=set(it.combinations(range(k),2))-{(0,1),(2,3)}
        else:
            assert k==9 and q['first']==[2] and q['next_pair']==[3,4]
            F=set(it.combinations(range(2,9),2))-{(3,4)}|{(0,2)}|{(1,u)for u in range(3,9)}
        assert W==F|{(p,r)}|{(u,j)for u,j in it.product(S,(p,r))}
        for j,U in enumerate(A):
            B=nx.Graph(sorted(U));b,R=nx.check_planarity(B);assert b;R.check_structure()
            X=nx.PlanarEmbedding();X.set_data({int(u):v for u,v in z['rotations'][j].items()});X.check_structure()
            assert {e(u,v)for u,v in X.edges()}==U
            V=set();F0=[X.traverse_face(u,v,V)for u,v in X.edges()if (u,v)not in V]
            D={frozenset(Q)for Q in F0 if len(set(Q)&set(z['ports']))>=2}
            assert D=={frozenset(Q)for Q in z['port_faces'][j]}
        print(f.name,n,len(W),list(map(len,A)))

if __name__=='__main__':main()
