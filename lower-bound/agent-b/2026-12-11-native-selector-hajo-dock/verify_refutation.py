"""Independently validate retained geometric clauses and DRAT traces."""
import json,subprocess,sys
from pathlib import Path
D=Path(__file__).parent
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from earth_moon_certificate import read_graph,partition_formula,validate_obstruction
X=json.loads((D/'exact-ten.json').read_text())
for path,i,expected in (('refutation',0,(42,229)),('refutation-sparse',2,(40,225))):
 P=D/path;n,F,_=read_graph(P/'graph.json');assert (n,len(F))==expected
 assert set(map(tuple,X[i]['edges']))==set(F)
 O=[validate_obstruction(n,F,o,set(F))for o in json.loads((P/'obstructions.json').read_text())]
 _,Q=partition_formula(n,F,O)
 C=[[int(v)for v in l.split()]for l in (P/'core.cnf').read_text().splitlines()if l and l[0] not in 'cp']
 assert all(x[-1]==0 for x in C) and {frozenset(x[:-1])for x in C}<={frozenset(x)for x in Q}
 R=subprocess.run([sys.argv[2],str(P/'core.cnf'),str(P/'core.drat'),'-I'],capture_output=True,text=True,check=True)
 assert 's VERIFIED'in R.stdout.splitlines()
 print(n,len(F),'validated',len(C),'actual geometry clauses with checked refutation.')
