"""Replay native right support, guard relocation, and the exact left-side obstructions."""
from pathlib import Path
import gzip,json,subprocess,sys,tempfile,itertools as I
from rotation_replay import verify_pages
D=Path(__file__).parent
e=lambda u,v:tuple(sorted((u,v)))
cl=lambda U:{e(u,v)for u,v in I.combinations(U,2)}
bp=lambda U,V:{e(u,v)for u,v in I.product(U,V)}
def ore(R,k,s):
 assert len(R)==2*k-1
 U,V=R[:k],R[k:]
 return (cl(U)-{e(*U[:2])})|cl(V)|bp(U[:1],V[:s])|bp(U[1:2],V[s:])
X=json.loads((D/'examples.json').read_text())['two_real_omissions']
Z=json.loads((D/'replay/new-guards.json').read_text())
P=json.loads((D/'replay/right-native.json').read_text())
F=verify_pages(P);ix={u:i for i,u in enumerate(P['source_labels'])}
def induced(G,f):return {e(f[u],f[v])for u,v in G if u in f and v in f}
for x in X:
 if x['omitted'][1]!=18:continue
 assert F==induced(set(map(tuple,x['full_edges'])),ix)
w=P['word9'];assert len(w)==15 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in F)
print('native 15/75 right spoke, exactly nine from the joined rank-six body and dock')
for x in Z:
 n=x['num_vertices'];a=n-1;G=set(map(tuple,x['edges']));L,R=x['dock'];H,J=x['bodies'];t,u=x['omitted'];Q=set(x['guards']);p,b,s,c=x['parameters']
 assert n==30 and set(L+R+H+J)==set(range(29)) and Q<=set(R)
 if not Q:assert F==induced(G,ix)
 C=(set(H+J)-{t,u})|Q
 K=cl(L)|cl(R)|ore(H,p,b)|ore(J,s,c)|bp(L,H)|bp(R,J)
 K|=bp([a],C)|{e(t,u)}|bp(L,[u])|bp(set(R)-Q,[t])|bp(L,set(R)-Q)
 assert G==K
 # The only common dock hue must have its R endpoint in Q; a single-dock
 # hue is vetoed at the opposite omission. Both other possibilities repeat
 # across the old omission edge.
 w=x['coloring'];assert len(w)==n and set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in G)
 print(n,len(G),'exact ten, relocated dock guards',sorted(Q))
if len(sys.argv)<3:raise SystemExit(0)
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from earth_moon_certificate import validate_obstruction,partition_formula
for o in json.load(gzip.open(D/'replay/left-geometry.json.gz','rt')):
 F=list(map(tuple,o['F']));n=o['n'];ix={u:j for j,u in enumerate(o['support'])}
 for x in X[o['i']*3:o['i']*3+3]:
  assert set(F)==induced(set(map(tuple,x['full_edges'])),ix)
 R=[validate_obstruction(n,F,t,set(F))for t in o['cuts']]
 _,C=partition_formula(n,F,R)
 rows=[l.split()for l in o['cnf'].splitlines()if l and l[0]not in 'pc']
 assert all(l[-1]=='0'for l in rows)
 assert {frozenset(map(int,l[:-1]))for l in rows}<={frozenset(r)for r in C}
 with tempfile.TemporaryDirectory()as t:
  D0=Path(t);p=D0/'core.cnf';q=D0/'core.drat';p.write_text(o['cnf']);q.write_text(o['drat'])
  z=subprocess.run([sys.argv[2],str(p),str(q),'-I'],capture_output=True,text=True,check=True)
  assert 's VERIFIED'in z.stdout.splitlines()
 print('Verified left obstruction',o['i'],n,len(F),len(rows),'necessary clauses.')
