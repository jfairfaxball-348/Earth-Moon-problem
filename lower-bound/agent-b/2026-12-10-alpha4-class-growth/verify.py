"""Check explicit old nine-colourings and the degree lower bound."""
import json,hashlib,tempfile,subprocess,sys
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
from rotation_replay import verify_pages

def verify(p,checker):
 d=json.loads(p.read_text());n=d['n'];E=verify_pages(d);k=d['at_most']
 assert n==34 and len(E)==191
 B=CardEnc.atmost(list(range(1,n+1)),k,top_id=n,encoding=EncType.cardnetwrk)
 C=list(B.clauses)
 for J,w in d['proof_classes']:
  assert len(J)in (2,3)and len(set(J))==len(J) and all(0<=v<n for v in J)
  assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)
  assert {u for u in range(n)if w[u]==w[J[0]]}==set(J)
  C.append([u+1 for u in J])
 sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest()
 with tempfile.TemporaryDirectory()as t:
  q=Path(t)/'input.cnf'
  q.write_text(f'p cnf {B.nv} {len(C)}\n'+''.join(' '.join(map(str,r))+' 0\n'for r in C))
  assert sha(q)==d['CNF_sha256']
  proof=Path(t)/'proof.drat'
  with Solver(name='glucose4',bootstrap_with=C,with_proof=True)as s:
   assert s.solve() is False
   proof.write_text('\n'.join(s.get_proof())+'\n')
  r=subprocess.run([checker,str(q),str(proof)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=60)
  assert r.returncode==0 and 's VERIFIED'in r.stdout,r.stdout
 print('certified new degree at least',k+1,'after deleting-only old edges',p.name,len(d['proof_classes']))
if __name__=='__main__':
 for p in sorted(Path(__file__).parent.glob('alpha4-transversal-proof-*.json')):verify(p,sys.argv[1])
