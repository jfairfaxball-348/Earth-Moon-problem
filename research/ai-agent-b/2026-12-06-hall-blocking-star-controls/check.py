"""Independently replay actual two-page Hall-blocking controls."""
import argparse,collections,gzip,itertools,json
from pathlib import Path
import networkx as nx

def canonical(c):
    D={}
    return tuple(D.setdefault(v,len(D)) for v in c)

def planar(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(E))
    return nx.check_planarity(G)[0]

def fails(n,N,p,E):
    L=[set(range(9))-{p[u] for u in range(n) if (u,v) in E} for v in range(n,N)]
    return any(len(set.union(*S))<len(S) for k in range(1,len(L)+1) for S in itertools.combinations(L,k))

def main():
    p=argparse.ArgumentParser();p.add_argument('archive',type=Path);a=p.parse_args()
    z=json.loads(gzip.decompress(a.archive.read_bytes()))
    n=z['root']['n'];P=[set(map(tuple,z['root'][f'edges_part{i}'])) for i in (1,2)]
    E0=set.union(*P);assert not P[0]&P[1] and all(planar(n,E) for E in P)
    c0=z['face_ring_palette']
    assert len(c0)==n and set(c0)<=set(range(9)) and all(c0[u]!=c0[v] for u,v in E0)
    for r in z['runs']:
        S=r['palettes'];examples=r['controls'];warm=len(S)-len(examples)
        assert warm>0 and len(S)==len({tuple(c) for c in S})
        for c in S:assert len(c)==n and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in E0)
        y=collections.Counter()
        for j,q in enumerate(examples):
            N=q['n'];P0=[set(map(tuple,q[f'edges_part{i}'])) for i in (1,2)]
            assert N==n+r['nodes_added'] and not P0[0]&P0[1]
            assert all(0<=u<v<N for h in P0 for u,v in h) and all(planar(N,H) for H in P0)
            E=set.union(*P0)
            assert {e for e in E if e[1]<n}==E0
            assert set(itertools.combinations(range(n,N),2))<=E
            count=len(P0[0]&P[1])+len(P0[1]&P[0])
            assert count==q['moved_old_edges'] and count<=r['transfer_cap']
            y['all-scope-controls']+=1;y['transfers-'+str(count)]+=1
            for c in S[:warm+j]:
                assert fails(n,N,c,E),(r['nodes_added'],j)
            if fails(n,N,c0,E):y['reject-fixed-ring-palette']+=1
            c=q['colouring9']
            assert len(c)==N and set(c)<=set(range(9)) and all(c[u]!=c[v] for u,v in E)
            assert canonical(c[:n])==tuple(S[warm+j])
        print('added labels',r['nodes_added'],'warm palettes',warm,dict(y))
if __name__=='__main__':main()
