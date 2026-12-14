"""Optional proof generation. The verifier does not use PySAT."""
from cnf import formula
from templates import matrices
from pysat.solvers import Solver
import gzip,time
for m in matrices():
    key=''.join(map(str,m))
    import json
    n,c=formula(m,json.load(open("cuts.json")) if key=="3002" else ())
    print(key,n,len(c),flush=True)
    start=time.time()
    with Solver(name='glucose4',bootstrap_with=c,with_proof=True) as s:
        outcome=s.solve()
        print(outcome,s.accum_stats(),time.time()-start,flush=True)
        if outcome:continue
        lines=s.get_proof()
        with gzip.open(key+'.rup.gz','wt',compresslevel=4) as f:
            for line in lines:
                if not line.startswith('d'):
                    f.write(line+'\n')
            if not lines or lines[-1].strip()!='0':f.write('0\n')
