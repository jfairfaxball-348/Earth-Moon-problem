"""Independent literal-host and formula replays on small and planted cases."""
import itertools as it, random
import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver
from one_subdivision_cuts import append_cuts

def edge(u,v):return min(u,v),max(u,v)
def run(n,edges,rows,including):
    E={edge(*e) for e in edges};A={e:i+1 for i,e in enumerate(sorted(E))};C=CNF()
    C.extend([q,-q] for q in A.values())
    s=append_cuts(C,n,A,include_present=including)
    with Solver(name='g4',bootstrap_with=C) as P:
       for U,expect in rows:
          assert U<=E
          got=P.solve(assumptions=[q if e in U else -q for e,q in A.items()])
          assert got==expect,(n,U,got,expect,s)
    return s
def split_edge(B,e,x):
    T={edge(*f) for f in B.edges()};u,v=edge(*e);T.remove((u,v))
    return T|{edge(u,x),edge(v,x)}

def main():
 r=random.Random(108262);good=0
 for base in (nx.complete_bipartite_graph(3,3),nx.complete_graph(5)):
    n=len(base)+1;u,v=list(base.edges())[0];T=split_edge(base,(u,v),n-1);assert len(T)==len(base.edges())+1
    obs=nx.Graph(T);assert not nx.check_planarity(obs)[0]
    rows=[(T,False)]+[(T-{e},True) for e in T]
    for X in (T,T|{edge(u,v)}):
       s=run(n,X,rows,including=bool(X-T))
       assert s
    good+=len(rows)
 base=nx.complete_bipartite_graph(3,3);T=split_edge(base,(0,3),6);T.remove((3,6));T|={(3,7),(6,7)}
 assert not nx.check_planarity(nx.Graph(T))[0]
 s=run(8,T,[(T,False)]+[(T-{e},True) for e in T],False);assert s["k33_length_three_paths"]>=1
 good+=len(T)+1
 for n in (6,7,10):
    U=list(it.combinations(range(n),2))
    for y in range(12):
      E=set(r.sample(U,r.randrange(len(U)//2,len(U)+1)))
      rows=[]
      for _ in range(24):
         H=nx.Graph();H.add_nodes_from(range(n))
         for e in r.sample(sorted(E),len(E)):
             H.add_edge(*e)
             if not nx.check_planarity(H)[0]:H.remove_edge(*e)
         rows.append(({edge(*e) for e in H.edges()},True))
      run(n,E,rows,including=bool(y%2));good+=len(rows)
 print(f'Passed {good} planted and randomized ordinary-CNF scopes')
if __name__=='__main__':main()
