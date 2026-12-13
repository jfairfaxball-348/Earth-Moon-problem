"""Regenerate and independently check the balanced full-twin geometry obstruction."""
from argparse import ArgumentParser
from pathlib import Path
import hashlib,subprocess,tempfile
from pysat.solvers import Glucose4
from compact_model import C,dimacs

p=ArgumentParser(description=__doc__)
p.add_argument('--checker',required=True)
z=p.parse_args();F=dimacs()
with tempfile.TemporaryDirectory()as work:
 d=Path(work);i=d/'twins.cnf';o=d/'twins.drat';i.write_text(F)
 with Glucose4(bootstrap_with=C,with_proof=True)as s:
  assert s.solve() is False
  o.write_text('\n'.join(s.get_proof())+'\n')
 q=subprocess.run([z.checker,str(i),str(o)],capture_output=True,text=True,check=True)
 assert 's VERIFIED' in q.stdout
print('Verified independent DRAT for the necessary triangulation model.')
print('DIMACS SHA-256:',hashlib.sha256(F.encode()).hexdigest())
