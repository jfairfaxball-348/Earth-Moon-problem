"""Regenerate Glucose4 refutation and independently check it with drat-trim."""
import argparse,subprocess,sys,tempfile
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Solver

def main():
 p=argparse.ArgumentParser();p.add_argument('--checker',default='drat-trim');a=p.parse_args()
 here=Path(__file__).resolve().parent
 with tempfile.TemporaryDirectory() as d:
  d=Path(d);cnf=d/'wheel26.cnf';proof=d/'wheel26.drat'
  subprocess.run([sys.executable,str(here/'form.py'),str(here/'graph.json'),str(cnf)],check=True)
  with Solver(name='g4',bootstrap_with=CNF(from_file=str(cnf)).clauses,with_proof=True) as s:
   assert not s.solve();q=s.get_proof()
  assert q
  with proof.open('w') as f:
   for line in q:f.write(line.strip()+'\n')
   if q[-1].strip()!='0':f.write('0\n')
  r=subprocess.run([a.checker,str(cnf),str(proof),'-w'],check=True,capture_output=True,text=True,timeout=180)
  print(r.stdout)
  assert 's VERIFIED' in r.stdout and 's NOT VERIFIED' not in r.stdout
if __name__=='__main__':main()
