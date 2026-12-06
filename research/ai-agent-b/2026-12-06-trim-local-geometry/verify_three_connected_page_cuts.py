"""Independent stacked triangulations and intentionally disconnected pages."""
import itertools as it,random
import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver
from three_connected_page_cuts import append,supports
def main():
 r=random.Random(101706);tested=0
 for n in range(5,15):
   E=set(it.combinations(range(4),2));tri=list(it.combinations(range(4),3))
   for v in range(4,n):
      a,b,c=tri.pop(r.randrange(len(tri)))
      E.update(((a,v),(b,v),(c,v)));tri.extend(((a,b,v),(a,c,v),(b,c,v)))
   G=nx.Graph(E);assert len(E)==3*n-6 and nx.check_planarity(G)[0] and nx.node_connectivity(G)>=3
   A={e:i+1 for i,e in enumerate(it.combinations(range(n),2))}
   banks=[list(range(i,min(i+3,n))) for i in range(0,n,3)]
   P=supports(n,E,banks,(),30);assert len(P)>0
   for native in (False,True):
      from pysat.formula import CNFPlus
      C=CNFPlus() if native else CNF();C.nv=len(A);out=append(C,n,A,E,P,native=native)
      assert out
      with Solver(name='mc' if native else 'g4',bootstrap_with=C) as s:
         Q=lambda U:[q if e in U else -q for e,q in A.items()]
         assert s.solve(assumptions=Q(E))
         X=set(P[0]);Y=set(range(n))-X
         U=E & {e for e in A if set(e)<= X or set(e)<=Y}
         assert not s.solve(assumptions=Q(U))
      tested+=2
 print(f'Passed {tested} native and ordinary-CNF tests')
if __name__=='__main__':main()
