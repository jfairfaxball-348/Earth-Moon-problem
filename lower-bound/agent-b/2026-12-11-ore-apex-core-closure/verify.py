"""Check the exact labelled core inclusion, all core geometry clauses and the DRAT replay."""
import itertools as I,json,subprocess,sys
from pathlib import Path
D=Path(__file__).parent
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from earth_moon_certificate import read_graph,validate_obstruction,partition_formula
n,F,_=read_graph(D/'core-graph.json')
N,E,_=read_graph(D/'full.json')
S=sorted(set(range(N))-set(range(8,14))-{1,7})
assert (n,len(F),N,len(E),len(S))==(29,161,37,207,29)
m=dict(zip(S,range(n)))
def e(a,b):return tuple(sorted((a,b)))
assert set(F)=={e(m[u],m[v])for u,v in E if {u,v}<=set(S)}
def key(z):return frozenset(map(int,z))
lines=[l.split()for l in (D/'core.cnf').read_text().splitlines()if l and l[0]not in 'cp']
assert all(z[-1]=='0'for z in lines)
C={key(z[:-1])for z in lines}
O=[validate_obstruction(n,F,o,set(F))for o in json.loads((D/'obstructions.json').read_text())]
_,Q=partition_formula(n,F,O)
assert C<={key(z)for z in Q}
R=subprocess.run([sys.argv[2],str(D/'core.cnf'),str(D/'core.drat'),'-I'],text=True,check=True,capture_output=True)
assert 's VERIFIED'in R.stdout.splitlines()
print(len(C),'validated core clauses;',len(O),'actual obstructions.')
print('Induced 29/161 is not biplanar, hence neither is the 37/207 apex.')
