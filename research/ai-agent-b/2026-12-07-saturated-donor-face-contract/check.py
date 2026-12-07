"""Regenerate the deterministic donor-zone formula and independently verify a proof."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

from pysat.solvers import Solver
from build import build

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--checker',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--proof',type=Path,help='Alternatively verify an existing DRAT file.')
    a=p.parse_args()
    D=Path(__file__).resolve().parent
    meta=json.loads((D/'status.json').read_text())
    q=json.loads((D.parent/'2026-12-07-budgeted-rim-offset-constructions'/'control-413.json').read_text())['target']
    a.out.mkdir(exist_ok=True,parents=True)
    F=a.out/'zone.cnf';T=a.proof or a.out/'zone.drat'
    X=build(q,zone_only=True)
    assert len(X.clauses)==meta['clauses'] and X.nv==meta['variables']
    X.to_file(str(F))
    assert hashlib.sha256(F.read_bytes()).hexdigest()==meta['cnf_sha256']
    if not a.proof:
        with Solver(name='cadical195',bootstrap_with=X.clauses,with_proof=True)as s:
            assert s.solve_limited(expect_interrupt=True) is False
            ctypes.CDLL(None).fflush(None)
            p0=s.solver.prfile;p0.seek(0)
            with T.open('wb')as w:shutil.copyfileobj(p0,w)
    R=subprocess.run([str(a.checker.resolve()),str(F),str(T)],capture_output=True,text=True,check=True)
    assert 's VERIFIED' in R.stdout
    print(R.stdout.strip())

if __name__=='__main__':main()
