"""Check the 177-clause extracted UNSAT core against independently regenerated necessary clauses."""
import sys,json,subprocess
from pathlib import Path
D=Path(__file__).parent
S=Path(sys.argv[1]).resolve();sys.path.insert(0,str(S))
from earth_moon_certificate import read_graph,validate_obstruction,partition_formula
def key(row):return frozenset(map(int,row))
def clauses(p):
 t=[l.split()for l in p.read_text().splitlines()if l and l[0]not in 'cp']
 assert all(x[-1]=='0' for x in t)
 return {key(x[:-1])for x in t}
n,F,_=read_graph(D/'sparser-frame-60.json')
R=[validate_obstruction(n,F,o,set(F))for o in json.loads((D/'sixty-core-obstructions.json').read_text())]
_,Q=partition_formula(n,F,R)
C=clauses(D/'sixty-core.cnf');assert C<={key(x)for x in Q}
Y=subprocess.run([sys.argv[2],str(D/'sixty-core.cnf'),str(D/'sixty-core.drat'),'-I'],text=True,capture_output=True,check=True)
assert 's VERIFIED' in Y.stdout.splitlines()
print('60/337 independently excluded:',len(C),'necessary clauses;',len(R),'actual labelled obstruction sides')
