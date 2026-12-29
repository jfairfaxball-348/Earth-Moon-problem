# Exploratory biplanar split of induced carrier+B K7 subgroup patterns.
# A positive split is exact (NetworkX planar test); UNSAT needs proof recheck.
import itertools as it,time,sys,json
import networkx as nx
from pysat.solvers import Solver
from joint_support import read
h,e,adj=read('JCOcaOccbZ?')
groups=[[0,3,6,9],[1,4,7,10],[2,5,8,10]]
def build(sizes):
 edges=[(i,j) for i in range(h) for j in range(i+1,h) if adj[i]>>j&1]
 edges+=list(it.combinations(range(h,h+7),2))
 nxt=h
 for S,c in zip(groups,sizes):
  for v in range(nxt,nxt+c):edges += [(i,v) for i in S]
  nxt+=c
 return sorted(edges)
def run(sizes):
 start=time.monotonic();edges=build(sizes);ids={e:k+1 for k,e in enumerate(edges)}
 solver=Solver(name='cadical195',bootstrap_with=[[1]])
 cuts=0
 while time.monotonic()-start<60:
  solver.conf_budget(10000);r=solver.solve_limited()
  if r is None:continue
  if not r:print(sizes,'UNSAT exploratory',cuts,flush=True);return
  model=set(solver.get_model());split=[[e for e,k in ids.items() if (k in model)==bool(c)] for c in [0,1]]
  fail=False
  for c,L in enumerate(split):
   G=nx.Graph();G.add_nodes_from(range(h+7));G.add_edges_from(L)
   ok,K=nx.check_planarity(G,counterexample=True)
   if not ok:
    cut=[ids[tuple(sorted(e))]*(1 if c==0 else -1) for e in K.edges]
    solver.add_clause(cut);cuts+=1;fail=True
  if not fail:
   print(sizes,'SAT split verified',cuts,flush=True)
   with open('/tmp/carrier11_K7_'+''.join(map(str,sizes))+'.json','w') as f:json.dump(split,f)
   return
 print(sizes,'UNKNOWN',cuts,flush=True)
if __name__=='__main__':run(tuple(map(int,sys.argv[1])))
