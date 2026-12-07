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
    assert u!=v
    return tuple(sorted((u,v)))

def main(binary):
    z=json.loads((HERE/'control.json').read_text())
    P=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)]
    assert not P[0]&P[1] and sorted(map(len,P)) in ([62,67],[63,66])
    for W in P:
        G=nx.Graph()
        G.add_nodes_from(range(z['n']))
        G.add_edges_from(W)
        ok,em=nx.check_planarity(G)
        assert ok
        em.check_structure()
    c=z['colouring9']
    assert len(c)==z['n']==28 and set(c)==set(range(9))
    assert all(c[u]!=c[v]for u,v in set.union(*P))
    q=z['target']
    M=z['quotient_map']
    E=set(map(tuple,q['edges']))
    assert sorted(set(M))==list(range(q['n'])) and q['n']==24
    assert E=={e(M[u],M[v])for u,v in set.union(*P)} and len(E)==129
    assert len(q['colouring10'])==24 and set(q['colouring10'])==set(range(10))
    assert all(q['colouring10'][u]!=q['colouring10'][v]for u,v in E)

    p=HERE.parent/'2026-12-07-recolour-before-compacting'/'actual-compacted-25-24.json'
    previous=json.loads(p.read_text())['target']
    E0=set(map(tuple,previous['edges']))
    assert E0==set(map(tuple,z['old_target_edges']))
    assert E0-E=={(2,11)} and E-E0=={(2,9)}
    G0=nx.Graph(sorted(E0))
    G=nx.Graph(sorted(E))
    S={2,7,8,9}
    H=G0.subgraph(set(G0)-S)
    assert not nx.has_path(H,4,12)
    assert not nx.is_connected(G.subgraph(set(G)-S))
    assert nx.node_connectivity(G0)==4 and nx.node_connectivity(G)==4
    joined=G.copy()
    joined.add_edge(4,12)
    assert nx.is_connected(joined.subgraph(set(G)-S)) and nx.node_connectivity(joined)==5
    c0=z['ablation_nine_without_either']
    c1=z['ablation_nine_with_cut_crossing_alone']
    assert set(c0)==set(c1)==set(range(9)) and len(c0)==len(c1)==24
    assert all(c0[u]!=c0[v]for u,v in E0-{(2,11)})
    assert all(c1[u]!=c1[v]for u,v in (E0-{(2,11)})|{(4,12)})
    # The exact support is the chamber contact 2-9; the old shore
    # crossing can be exchanged safely against the old ten-word.
    assert {e(*w)for w in G.subgraph(S).edges()}=={(2,7),(2,9),(8,9)}
    assert max(map(len,nx.find_cliques(G)))==8

    # The proof uses colour-symmetry breaking on a verified clique.
    # Any proper nine-word can be renamed to fix its eight distinct hues.
    clique=tuple(range(8))
    assert set(it.combinations(clique,2))<=E
    def x(u,c):
        return 9*u+c+1
    F=[]
    for v in range(24):
        F.append(tuple(x(v,i)for i in range(9)))
        F.extend((-x(v,i),-x(v,j))for i,j in it.combinations(range(9),2))
    F.extend((-x(u,i),-x(v,i))for u,v in E for i in range(9))
    F.extend((x(u,i),)for i,u in enumerate(clique))
    cnf=HERE/'target.cnf'
    h,*lines=cnf.read_text().splitlines()
    assert h.split()==['p','cnf','216',str(len(F))]
    def canon(t):
        return tuple(sorted(t))
    assert collections.Counter(canon(q)for q in F)==collections.Counter(
        canon(tuple(map(int,l.split()))[:-1])for l in lines)
    if binary:
        with tempfile.TemporaryDirectory()as tmp:
            proof=Path(tmp)/'target.drat'
            proof.write_bytes(gzip.decompress((HERE/'target.drat.gz').read_bytes()))
            result=subprocess.run([str(Path(binary).resolve()),str(cnf),str(proof)],capture_output=True,text=True,check=True)
            assert 's VERIFIED' in result.stdout.splitlines()
            print('External DRAT: verified')
    print('28-label physical nine-colouring; 24-label target, the support swap and both ablation words verified.')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--drat-trim')
    main(p.parse_args().drat_trim)
