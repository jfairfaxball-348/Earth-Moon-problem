from o23j13hall import build,E
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
from collections import Counter
import itertools as I,json
for EE,g,hu in I.product([87,88],range(1,5),range(7)):
 B=build(EE,g,hu,42,False)
 if B is None:continue
 cnf,V,m,b,H=B
 for u in [0,hu]if 0<hu<6 else [0]:
  for t in ([6,6+g]if g<4 else[6]):
   C=cnf.clauses[:]+[[-m[u,t]]]
   for i,bound in [(u,7-int(u in H)),(t,5-int(t in H))]:
    C+=CardEnc.atleast([v for p,v in m.items()if i in p],bound=bound,vpool=V,encoding=EncType.seqcounter).clauses
   tally=Counter();examples={};maxpairs=0;maxU=0;maxT=0
   with Solver(name='cadical195',bootstrap_with=C)as s:
    while s.solve():
     M=set(s.get_model());R={p for p,v in m.items()if v in M};r=len(R);z=EE-73-r-len(H)
     md=[sum(i in p for p in R)for i in range(10)]
     P=[(v,w)for v in range(6)for w in range(6,10)if(v,w)not in R and md[v]>=7-int(v in H)and md[w]>=5-int(w in H)]
     # Record all patterns without canonical relabeling; pair forced u,t.
     maxpairs=max(maxpairs,len(P));maxU=max(maxU,len({v for v,w in P}));maxT=max(maxT,len({w for v,w in P}))
     key=(z,md[u],md[t],max(md[:6]),max(md[6:]),len(P),len({v for v,w in P}),len({w for v,w in P}))
     tally[key]+=1;examples[key]=sorted(R)
     s.add_clause([-v if p in R else v for p,v in m.items()])
   if tally:print(json.dumps(dict(E=EE,g=g,hu=hu,u=u,t=t,results=[(k,v,examples[k])for k,v in tally.items()])),flush=True)
