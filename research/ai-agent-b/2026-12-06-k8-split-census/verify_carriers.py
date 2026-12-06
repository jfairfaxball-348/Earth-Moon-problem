"""Check a three-carrier exposure certificate for every archived K8 split."""
import itertools as it,gzip,json
from pathlib import Path
import networkx as nx
from verify import graph

def main():
 D=Path(__file__).resolve().parent
 H=json.loads(gzip.decompress((D/'cores.json.gz').read_bytes()))
 T=json.loads(gzip.decompress((D/'carriers.json.gz').read_bytes()))
 U=tuple(it.combinations(range(8),2));V=set(range(8));X=set(U);R=H['red_masks']
 assert len(T)==len(R)==2198
 seen=set()
 for q in T:
    i=q['index'];assert 0<=i<len(R) and i not in seen;seen.add(i)
    A,B,C=map(set,q['supports'])
    assert A and B and C and A|B|C==V and not (A&B or B&C or C&A)
    E={u for j,u in enumerate(U) if R[i]>>j&1}
    assert q['red_edges']==len(E)
    G=graph(9,E|{(u,8) for u in A})
    H0=graph(10,(X-E)|{(u,8) for u in B}|{(u,9) for u in C})
    assert nx.check_planarity(G)[0] and nx.check_planarity(H0)[0]
 assert len(seen)==2198
 print('Verified a literal one-plus-two carrier certificate in every ordered K8 split.')
if __name__=='__main__':main()
