"""Certify the finite K10-minus-3-matching quiet-port restrictions."""
import argparse,json
from pathlib import Path
from itertools import combinations
import networkx as nx
from pysat.card import CardEnc
from pysat.formula import CNF
from pysat.solvers import Glucose4
def problem(quiet,ghost):
 n=10
 E=set(combinations(range(n),2))-{(0,1),(2,3),(4,5)}
 Z={e:i for i,e in enumerate(sorted(E),1)}
 C=[[Z[e]]for e in Z if set(e)&set(quiet)]
 top=len(Z)
 for sg,limit in [(1,24),(-1,24-3*len(quiet))]:
  ca=CardEnc.atmost([sg*i for i in Z.values()],limit,top_id=top);top=max(top,ca.nv);C+=ca.clauses
 return Z,C,set(combinations((0,2,4),2)) if ghost else set()
def certify(cases,work):
 for label,quiet,ghost in cases:
  Z,C,F=problem(quiet,ghost)
  for j,H in json.loads(Path(__file__).resolve().with_name(label+'-cuts.json').read_text()):
   W={tuple(e)for e in H}
   assert j in (0,1) and W<=(set(Z)|F)
   G=nx.Graph();G.add_edges_from(W)
   assert not nx.check_planarity(G)[0]
   C.append([(2*j-1)*Z[e]for e in sorted(W-F)])
  CNF(from_clauses=C).to_file(str(work/(label+'.cnf')))
  with Glucose4(bootstrap_with=C,with_proof=True)as s:
   assert not s.solve()
   (work/(label+'.drat')).write_text('\n'.join(s.get_proof())+'\n')
  print(label,'independently verified',len(C),'base+geometry clauses; replay DRAT separately',flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--work',type=Path,default=Path('/tmp'))
 args=ap.parse_args();cases=[('two-quiet-outputs',(1,3),False)]
 certify(cases,args.work)
