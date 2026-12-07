"""Check the necessary triangulation/link formula for the exact triple-bank donor."""
import argparse
import ctypes
import hashlib
import itertools as it
import json
import shutil
import subprocess
from pathlib import Path

import networkx as nx
from pysat.formula import IDPool
from pysat.solvers import Solver

from build import formula

def main():
    p=argparse.ArgumentParser();p.add_argument('--out',required=True,type=Path);p.add_argument('--checker',type=Path,default=Path('em-checkers/drat-trim'));a=p.parse_args()
    O=a.out;O.mkdir(exist_ok=True,parents=True);F=O/'donor.cnf';D=O/'donor.drat';C=formula();C.to_file(str(F))
    def put(s,**kw):(O/'status.json').write_text(json.dumps(dict(state=s,clauses=len(C.clauses),variables=C.nv,**kw)))
    put('checking')
    with Solver(name='cadical195',bootstrap_with=C.clauses,with_proof=True)as S:
        while True:
            S.conf_budget(20000);v=S.solve_limited()
            if v is not None:break
        if v is not False:put('satisfies_necessary_conditions_only');return
        ctypes.CDLL(None).fflush(None)
        f=S.solver.prfile;f.seek(0)
        with D.open('wb')as out:shutil.copyfileobj(f,out)
    r=subprocess.run([str(a.checker.resolve()),str(F),str(D)],capture_output=True,text=True,timeout=45)
    (O/'drat.log').write_text(r.stdout+r.stderr)
    if r.returncode==0 and 's VERIFIED'in r.stdout:
        put('verified_exact_donor_unsat',cnf_sha256=hashlib.sha256(F.read_bytes()).hexdigest(),drat_sha256=hashlib.sha256(D.read_bytes()).hexdigest(),drat_bytes=D.stat().st_size)
    else:put('external_checker_rejected')

if __name__=='__main__':main()
