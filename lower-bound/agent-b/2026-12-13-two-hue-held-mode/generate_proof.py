"""Regenerate the finite exact held-mode proof with PySAT; use replay.py for independent checking."""
from pathlib import Path
import gzip,base64,json
from pysat.solvers import Glucose4
from replay import master
P=Path(__file__).parent
d=json.loads(gzip.decompress(base64.b64decode((P/'frames.b64').read_bytes())))
F=master(d['held'])
with Glucose4(bootstrap_with=F,with_proof=True)as s:
 assert not s.solve()
 proof='\n'.join(s.get_proof())+'\n'
(P/'proof.b64').write_bytes(base64.encodebytes(gzip.compress(proof.encode(),mtime=0)))
