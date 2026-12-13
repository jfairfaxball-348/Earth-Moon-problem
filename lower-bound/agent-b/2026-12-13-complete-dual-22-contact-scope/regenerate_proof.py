"""Regenerate and independently replay the fixed, public finite contact master."""
import sys,tempfile,subprocess,hashlib
from pathlib import Path
from pysat.solvers import Glucose4
from replay import make,read
checker=sys.argv[1]if len(sys.argv)>1 else 'drat-trim'
D=read();M,n=make(D)
with tempfile.TemporaryDirectory()as tmp:
 P=Path(tmp);cnf=P/'dual-master.cnf';trace=P/'dual-master.drat'
 cnf.write_text(M.text())
 with Glucose4(bootstrap_with=M.C,with_proof=True)as s:
  assert not s.solve()
  trace.write_text('\n'.join(s.get_proof())+'\n')
 q=subprocess.run([checker,str(cnf),str(trace)],capture_output=True,text=True,check=True)
 assert 's VERIFIED' in q.stdout
 print('VERIFIED: over the fixed 22/91 donor, no dual receiver support can yield ten colours in two planar layers.')
 print('DIMACS SHA-256:',hashlib.sha256(cnf.read_bytes()).hexdigest())
 print('Verified positive support cuts:',n)
