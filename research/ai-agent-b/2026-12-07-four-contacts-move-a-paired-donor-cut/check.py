import argparse
import collections
import gzip
import itertools as it
import json
from pathlib import Path
import subprocess
import tempfile
import networkx as nx
HERE=Path(__file__).resolve().parent
def e(u,v):
    return tuple(sorted((u,v)))

def main(binary):
    z=json.loads((HERE/'control.json').read_text())
    n=z['n']
    c=z['colouring9']
    M=z['quotient_map']
    P=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)]
    assert n==37 and not P[0]&P[1] and len(c)==37 and set(c)==set(range(9))
    for W in P:
        G=nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(W)
        ok,A=nx.check_planarity(G)
        assert ok
        A.check_structure()
        assert all(c[u]!=c[v]for u,v in W)
    q=z['target']
    n=q['n']
    E=set(map(tuple,q['edges']))
    assert n==32 and len(E)==170 and set(M)==set(range(n))
    assert {e(M[u],M[v])for u,v in set.union(*P)}==E
    U=q['colouring10']
    assert len(U)==32 and set(U)==set(range(10))and all(U[u]!=U[v]for u,v in E)
    old=set(map(tuple,z['old_target_edges']))
    assert len(old)==170
    assert E-old=={(3,17),(6,28),(7,24),(9,23)}
    assert old-E=={(6,23),(7,17),(8,17),(9,28)}
    B=nx.Graph(sorted(old))
    H=nx.Graph(sorted(E))
    S={6,9}
    assert nx.node_connectivity(B)==2 and nx.node_connectivity(H)==3
    assert not nx.has_path(B.subgraph(set(B)-S),7,24)
    assert nx.is_connected(H.subgraph(set(H)-S))

    # The only unit clauses pin distinct hues on a legitimate
    # eight-clique; any proper nine-word may be renamed to them.
    C=HERE/'target.cnf'
    h,*rows=C.read_text().splitlines()
    clauses=[tuple(map(int,w.split()))[:-1]for w in rows]
    unit=[W[0]for W in clauses if len(W)==1]
    assert len(unit)==8 and sorted((v-1)%9 for v in unit)==list(range(8))and min(unit)>0
    K=sorted((v-1)//9 for v in unit)
    assert len(set(K))==8 and all(0<=v<n for v in K)and set(it.combinations(K,2))<=E
    var=lambda u,i:9*u+i+1
    expected=[]
    for u in range(n):
        expected.append(tuple(var(u,k)for k in range(9)))
        expected.extend((-var(u,i),-var(u,j))for i,j in it.combinations(range(9),2))
    expected.extend((-var(u,k),-var(v,k))for u,v in E for k in range(9))
    expected.extend((v,)for v in unit)
    assert h.split()==['p','cnf',str(9*n),str(len(expected))]
    canonical=lambda V:collections.Counter(tuple(sorted(W))for W in V)
    assert canonical(clauses)==canonical(expected)
    if binary:
        with tempfile.TemporaryDirectory()as tmp:
            proof=Path(tmp)/'target.drat'
            content=b''.join(f.read_bytes()for f in sorted(HERE.glob('target.drat.gz.part-*')))
            proof.write_bytes(gzip.decompress(content))
            s=subprocess.run([str(Path(binary).resolve()),str(C),str(proof)],check=True,capture_output=True,text=True)
            assert 's VERIFIED' in s.stdout.splitlines()
            print('External DRAT: verified')
    print('Four-for-four replacement, 37-label nine-word and target CNF verified.')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--drat-trim')
    main(p.parse_args().drat_trim)
