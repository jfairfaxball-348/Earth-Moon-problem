"""Replay exact unrestricted nonbiplanarity of the real-omissions 24/129 graph."""
from pathlib import Path
import gzip,json,subprocess,sys,tempfile
D=Path(__file__).parent
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from earth_moon_certificate import read_graph,validate_obstruction,partition_formula
n,F,_=read_graph(D/'five-leaf-three-actual-omissions.json')
assert (n,len(F))==(24,129)
G=json.load(gzip.open(D/'three-omissions-geometry.json.gz','rt'))
V=[s.split()for s in G['core'].splitlines()if s and s[0] not in 'pc']
assert all(x[-1]=='0'for x in V)
C=[list(map(int,x[:-1]))for x in V]
O=[validate_obstruction(n,F,o,set(F))for o in G['cuts']]
_,Q=partition_formula(n,F,O)
assert {frozenset(x)for x in C}<={frozenset(x)for x in Q}
assert len(O)==745 and len(C)==1128
print(len(O),'independently checked geometric obstructions;',len(C),'necessary clauses',flush=True)
with tempfile.TemporaryDirectory() as t:
 p=Path(t);cnf=p/'core.cnf';cnf.write_text(G['core'])
 if len(sys.argv)>3:proof=Path(sys.argv[3]).resolve()
 else:
  from pysat.solvers import Glucose4
  proof=p/'regenerated.drat'
  with Glucose4(bootstrap_with=C,with_proof=True)as s:
   assert s.solve() is False
   proof.write_text('\n'.join(s.get_proof())+'\n')
 r=subprocess.run([str(Path(sys.argv[2]).resolve()),str(cnf),str(proof),'-I'],text=True,capture_output=True,check=True)
 assert 's VERIFIED'in r.stdout.splitlines()
print('Verified: the exact-ten real-omissions graph is not biplanar.')
