import itertools as it
import json
import runpy
from pathlib import Path

import networkx as nx

P=Path(__file__).resolve().parent
D=runpy.run_path(str(P.parent/'2026-12-07-rim-offset-donor-routing'/'check.py'))
edge,donor=D['e'],D['donor']

def main():
    for p in sorted(P.glob('control-*.json')):
        z=json.loads(p.read_text());n=z['n'];P0=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
        assert not P0[0]&P0[1]
        E=set.union(*P0);C=z['colouring9'];assert len(C)==n and len(set(C))==9
        for W in P0:
            G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(W)
            ok,R=nx.check_planarity(G);assert ok;R.check_structure()
            assert all(C[u]!=C[v]for u,v in W)
        A=[donor(v)for v in z['donors']];V=[K|S for K,S,F in A]
        assert len(V[0]|V[1])==13 and len(A[0][2]|A[1][2])==65 and len(A[0][2]&A[1][2])==35
        g,h=z['regulators'];F=A[0][2]|A[1][2]|{edge(g,h)}
        bag=set.union(*(set(W)for W in z['omitted_bags']))
        for r,W,B in zip((g,h),V,z['omitted_bags'],strict=True):
            assert set(B)<=W
            F|={edge(r,u)for u in W-set(B)}
        U=z['centres']
        assert len(U)==2 and len(bag)<=6
        F|={edge(c,u)for c,u in it.product(U,bag)}
        assert F==E
        print(p.name,n,len(E),list(map(len,P0)),'shared omission bag',sorted(bag))

if __name__=='__main__':main()
