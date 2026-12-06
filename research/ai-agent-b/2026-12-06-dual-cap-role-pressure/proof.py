"""Generate a CaDiCaL binary DRAT and verify it with external drat-trim."""
import hashlib,shutil,subprocess
from ctypes import CDLL
from pathlib import Path
from tempfile import TemporaryDirectory
from pysat.formula import CNF
from pysat.solvers import Solver

def check_binary(F,checker):
    with TemporaryDirectory() as d:
        a=Path(d)/'proof.cnf';b=Path(d)/'proof.drat'
        CNF(from_clauses=F).to_file(str(a))
        with Solver(name='cadical195',bootstrap_with=F,with_proof=True) as s:
            assert s.solve() is False
            # PySAT's callback writes to a libc FILE*. Flushing only the
            # Python tempfile does not expose its final buffered bytes.
            assert CDLL(None).fflush(None)==0
            q=s.solver.prfile;q.seek(0)
            with b.open('wb') as f:shutil.copyfileobj(q,f)
        assert b.stat().st_size>0
        x=subprocess.run([str(Path(checker).resolve()),str(a),str(b)],capture_output=True,text=True,check=True)
        assert 's VERIFIED' in x.stdout
        with b.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
        return dict(clauses=len(F),sha256=sha,bytes=b.stat().st_size)
