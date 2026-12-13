"""Validate the exact induced obstruction, then independently recheck a DRAT proof."""
from pathlib import Path
import gzip,json,subprocess,sys,tempfile
D=Path(__file__).parent
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from earth_moon_certificate import read_graph,validate_obstruction,partition_formula
if len(sys.argv)>3 and sys.argv[3]=='unspliced':
 D=D/'unspliced'
 sys.argv.pop(3)
 expected=(27,144,41,229,27)
else:expected=(27,145,41,230,27)
n,F,_=read_graph(D/'core-graph.json')
N,E,_=read_graph(D/'full-graph.json')
S=json.loads((D/'full-graph.json').read_text())['induced_labels'];labels=dict(zip(S,range(len(S))))
assert (n,len(F),N,len(E),len(labels))==expected
assert set(F)=={tuple(sorted((labels[u],labels[v])))for u,v in E if u in labels and v in labels}
D0=json.load(gzip.open(D/'geometry.json.gz','rt'))
def k(x):return frozenset(map(int,x))
V=[s.split()for s in D0['core'].splitlines()if s and s[0] not in 'pc']
assert all(x[-1]=='0'for x in V)
C={k(x[:-1])for x in V}
O=[validate_obstruction(n,F,o,set(F))for o in D0['cuts']]
_,Q=partition_formula(n,F,O)
assert C<={k(x)for x in Q}
print(f'Induced {n}/{len(F)}: independently validated',len(O),'obstructions and',len(C),'necessary clauses.',flush=True)
with tempfile.TemporaryDirectory() as t:
  p=Path(t);cnf=p/'core.cnf';cnf.write_text(D0['core'])
  if len(sys.argv)>3:
    proof=Path(sys.argv[3]).resolve()
  else:
    from pysat.solvers import Glucose4
    proof=p/'regenerated.drat'
    with Glucose4(bootstrap_with=[list(map(int,x[:-1]))for x in V],with_proof=True)as s:
      assert s.solve() is False
      proof.write_text('\n'.join(s.get_proof())+'\n')
  r=subprocess.run([sys.argv[2],str(cnf),str(proof),'-I'],text=True,capture_output=True,check=True)
  assert 's VERIFIED'in r.stdout.splitlines()
print(f'Independent DRAT verification: {n}/{len(F)} is not biplanar, hence neither is {N}/{len(E)}.')
