#!/usr/bin/env python3
"""Independently replay the five DRAT proofs with a provided drat-trim binary."""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import hashlib
import json
import subprocess
from build_cnf import build

BASE=Path(__file__).parent
P=ArgumentParser()
P.add_argument('--drat-trim',type=Path,required=True)
args=P.parse_args()
checker=args.drat_trim.resolve()
D=json.loads((BASE/'candidates.json').read_text())
M=json.loads((BASE/'case-3-to-1.json').read_text())
assert sorted(M)==list(range(25))
assert {tuple(sorted((M[u],M[v])))for u,v in D[3]['edges']}=={tuple(e)for e in D[1]['edges']}
print('case 3 is isomorphic to case 1')
H=json.loads((BASE/'proof-sha256.json').read_text())
for i in [0,1,2,4,5]:
    raw=(BASE/f'case-{i}.trimmed.drat.gz').read_bytes()
    assert hashlib.sha256(raw).hexdigest()==H[str(i)]
    with TemporaryDirectory(prefix='earth-moon-face-closure-') as z:
        c=Path(z)/'input.cnf';p=Path(z)/'proof.drat';p.write_bytes(gzip.decompress(raw))
        n,C=build(D[i])
        with c.open('w') as f:
            print('p cnf',n,len(C),file=f)
            for L in C:print(*L,0,file=f)
        r=subprocess.run([str(checker),str(c),str(p),'-i','-t','60'],capture_output=True,text=True)
        assert r.returncode==0 and 's VERIFIED' in r.stdout, r.stdout+r.stderr
        print('case',i,'VERIFIED',len(D[i]['edges']),'edges')
