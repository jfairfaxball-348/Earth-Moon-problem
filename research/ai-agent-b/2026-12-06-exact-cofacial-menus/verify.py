"""All maximal old-page star supports, over all planar embeddings."""
import argparse,gzip,json,subprocess,tempfile
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver

def graph(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);return G

def replay(A,output=None):
    n=A['n'];P=set(map(tuple,A['page']));V=set(range(n))
    assert A['state']=='complete' and all(0<=u<v<n for u,v in P) and nx.check_planarity(graph(n,P))[0]
    C=[]
    for L in A['maximal_supports']:
       S=set(L);assert len(S)==len(L) and S<=V
       assert nx.check_planarity(graph(n+1,P|{(v,n) for v in S}))[0]
       C.append([v+1 for v in sorted(V-S)])
    A0=[frozenset(L) for L in A['maximal_supports']]
    assert A0 and all(not K<=G for i,K in enumerate(A0) for j,G in enumerate(A0) if i!=j)
    for W in A['nonplanar_stars']:
       E=set(map(tuple,W));R={u for u,v in E if v==n}
       assert R and R<=V and E<=(P|{(u,n) for u in R})
       assert not nx.check_planarity(graph(n+1,E))[0]
       C.append([-(v+1) for v in sorted(R)])
    if output is not None:
       with open(output,'w') as f:
          f.write(f'p cnf {n} {len(C)}\n')
          for c in C:f.write(' '.join(map(str,c))+' 0\n')
    if [] not in C:
       with Solver(name='g4',bootstrap_with=C) as S:assert not S.solve()
    return len(A0),len(A['nonplanar_stars']),max(map(len,A0))


def main():
 p=argparse.ArgumentParser();p.add_argument('--checker');a=p.parse_args()
 D=Path(__file__).resolve().parent
 H=json.loads(gzip.decompress((D/'evidence.json.gz').read_bytes()))
 assert len(H)==len({r['name'] for r in H})==10
 counts=[0,0]
 with tempfile.TemporaryDirectory() as temp:
    F=Path(temp)/'support.cnf';G=Path(temp)/'support.drat'
    for r in H:
       n,m,u=replay(r['scope'],F)
       counts[0]+=n;counts[1]+=m
       if a.checker:
          G.write_text(r['proof'])
          Z=subprocess.run([a.checker,str(F),str(G)],capture_output=True,text=True,timeout=60)
          assert 's VERIFIED' in Z.stdout
       print(r['name'],n,m,u,flush=True)
 assert counts==[541,2856]
 print('Verified ten complete cofacial menus with 541 maximal supports.')
if __name__=='__main__':main()
