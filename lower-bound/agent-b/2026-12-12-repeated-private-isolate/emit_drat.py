"""Optional reproduction of the independently replayed refutation; requires PySAT Glucose4."""
import hashlib,sys
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Glucose4
def run():
    source=Path(sys.argv[1])if len(sys.argv)>1 else Path('master.cnf')
    output=Path(sys.argv[2])if len(sys.argv)>2 else Path('master.drat')
    formula=CNF(from_file=str(source))
    with Glucose4(bootstrap_with=formula.clauses,with_proof=True)as S:
        assert S.solve() is False
        proof=S.get_proof()
        if proof[-1].strip()!='0':
            proof.append('0')
        out=('\n'.join(proof)+'\n').encode('ascii')
        output.write_bytes(out)
        print('UNSAT',len(proof),'proof lines; SHA-256',hashlib.sha256(out).hexdigest())
if __name__=='__main__':run()
