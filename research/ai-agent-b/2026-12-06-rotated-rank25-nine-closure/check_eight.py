"""Check exact-eight calibration using a literal K8 and a proper 8-colouring."""
import gzip,itertools,json,sys
from pathlib import Path
import networkx as nx

def main():
    for q in json.loads(gzip.decompress(Path(sys.argv[1]).read_bytes())):
        n=q['n'];parts=[{tuple(e) for e in q[f'edges_part{j}']} for j in (1,2)]
        assert not parts[0]&parts[1]
        edges=set.union(*parts)
        for P in parts:
            assert all(0<=u<v<n for u,v in P)
            G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(P)
            assert nx.check_planarity(G)[0]
        pal=q['colouring8']
        K=sorted(q['clique8'])
        assert len(K)==len(set(K))==8 and all(0<=u<n for u in K)
        assert set(itertools.combinations(K,2))<=edges
        assert len(pal)==n and set(pal)<=set(range(8)) and all(pal[u]!=pal[v] for u,v in edges)
        print(q['label'],n,len(edges),'exactly eight via literal K8 and 8-colouring')

if __name__=='__main__':
    main()
