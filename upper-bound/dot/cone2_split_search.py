import networkx as nx, itertools,sys,time,json
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool,CNF
sizes=[3,2,3,3,2];bags=[i for i,s in enumerate(sizes) for _ in range(s)]
base=list(range(len(bags)));n=15
E=[(a,b) for a,b in itertools.combinations(range(n),2) if a>=13 or b>=13 or (bags[a]-bags[b])%5 in (0,1,4)]
assert len(E)==71
idx={e:i+1 for i,e in enumerate(E)}
C=CNF();V=IDPool(start_from=len(E)+1)
for sign in (1,-1):C.extend(CardEnc.atmost([sign*i for i in range(1,len(E)+1)],bound=3*n-6,vpool=V,encoding=EncType.seqcounter).clauses)
C.append([1])
# Symmetry: order spoke layer choices from the two universal vertices within each twin bag.
# Use only first edge fixed, no other sym breaking needed for a positive split.
t=time.monotonic();cuts=[]
with Solver(name='cadical195',bootstrap_with=C.clauses) as S:
 for it in range(200000):
  if not S.solve():
   print('UNSAT',it,time.monotonic()-t,flush=True);break
  M=set(S.get_model());layers=[[e for e in E if (idx[e] in M)==bool(k)] for k in (0,1)]
  good=True
  for k,L in enumerate(layers):
   g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(L)
   p,obs=nx.check_planarity(g,counterexample=True)
   if not p:
    good=False
    clause=[(1 if k==0 else -1)*idx[tuple(sorted(e))] for e in obs.edges()]
    S.add_clause(clause);cuts.append(clause)
  if good:
   print('BIPLANAR',it,time.monotonic()-t,json.dumps(layers),flush=True);break
  if it%1000==0:print('iter',it,'cuts',len(cuts),'time',time.monotonic()-t,flush=True)
 else:print('LIMIT',len(cuts),flush=True)
json.dump(cuts,open('/tmp/cone2cuts.json','w'))
