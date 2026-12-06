"""Independent structural replay of every three-edge transfer scope."""
import argparse,collections,gzip,itertools,json
from pathlib import Path
import networkx as nx
from check import subdivision
def bits(m):
    while m:
        b=m&-m;m-=b;yield b.bit_length()-1
def read(f):return json.loads(gzip.decompress(Path(f).read_bytes()))
def main():
    p=argparse.ArgumentParser();p.add_argument('base_atlas',type=Path);p.add_argument('triple_atlas',type=Path);a=p.parse_args()
    A=read(a.base_atlas)['root'];Z=read(a.triple_atlas)
    assert Z['state']=='complete' and A['n']==38 and Z['root_order']==38
    P=[set(map(tuple,A[f'edges_part{k}'])) for k in (1,2)]
    E=sorted(P[0]|P[1]);ix={e:j for j,e in enumerate(E)}
    assert len(E)==193 and not P[0]&P[1]
    B=[sum(1<<ix[e] for e in H) for H in P];V=[1<<j for j in range(len(E))]
    D=[collections.defaultdict(list),collections.defaultdict(list)]
    for j,L in enumerate(Z['obstruction_masks']):
        for W in L:
            assert 0<W<1<<len(E)
            subdivision({E[i] for i in bits(W)})
            R=W&B[j]
            D[j][W^R].append(R)
    included={tuple(index) for index in Z['feasible_moves']}
    assert len(included)==len(Z['feasible_moves'])
    count=0;seen=set()
    for i,j,k in itertools.combinations(range(len(E)),3):
        count+=1
        ti,tj,tk=V[i],V[j],V[k];T=ti|tj|tk
        if (i,j,k) in included:
            seen.add((i,j,k))
            for base in B:
                G=nx.Graph();G.add_nodes_from(range(38));G.add_edges_from(E[i] for i in bits(base^T))
                assert nx.check_planarity(G)[0],(i,j,k)
            continue
        S=(0,ti,tj,tk,ti|tj,ti|tk,tj|tk,T)
        assert any(any(A&T==0 for A in U.get(s,())) for U in D for s in S),(i,j,k)
    assert seen==included and count==Z['enumerated']
    print('exactly-three choices',count,'feasible',len(included),'excluded',count-len(included))
if __name__=='__main__':main()
