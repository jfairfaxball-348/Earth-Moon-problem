"""Produce and independently check a Glucose4 refutation for one edit."""
import argparse,gzip,hashlib,json,subprocess
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Solver
from form import make

def run():
 a=argparse.ArgumentParser();a.add_argument('--case',type=int,required=True);a.add_argument('--out',type=Path,required=True)
 a.add_argument('--checker',default='drat-trim');a.add_argument('--check-seconds',type=int,default=150);p=a.parse_args()
 p.out.mkdir(exist_ok=True,parents=True)
 with gzip.open(Path(__file__).with_name('scopes.json.gz'),'rt') as f:D=json.load(f)
 G=next(q for q in D if q['index']==p.case);F=make(G['graph'],G['status'],G['thin'])
 c=p.out/'model.cnf';g=p.out/'glucose.drat';v=p.out/'receipt.txt'
 CNF(from_clauses=F).to_file(str(c))
 print(p.case,hashlib.sha256(c.read_bytes()).hexdigest(),len(F),flush=True)
 with Solver(name='g4',bootstrap_with=F,with_proof=True) as s:
  assert not s.solve();P=s.get_proof()
 assert P
 with g.open('w') as f:
  for line in P:f.write(line.strip()+'\n')
  if P[-1].strip()!='0':f.write('0\n')
 with v.open('w') as f:
  z=subprocess.run([p.checker,str(c),str(g),'-w'],stdout=f,stderr=subprocess.STDOUT,timeout=p.check_seconds)
 s=v.read_text()
 assert z.returncode==0 and 's VERIFIED' in s and 's NOT VERIFIED' not in s
 print('s VERIFIED',p.case,flush=True)
if __name__=='__main__':run()
