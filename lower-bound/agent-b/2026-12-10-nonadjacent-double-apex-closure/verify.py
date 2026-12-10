"""Independent sufficient UNSAT screen: native layers must extend to two sphere triangulations."""
import itertools as I,json,sys,hashlib,subprocess
from pathlib import Path
from pysat.solvers import Solver
from pysat.card import CardEnc
def cnf(d):
 n=d['n'];V=range(n);P=list(I.combinations(V,2));E=set(map(tuple,d['edges']))
 A={(h,e):j+1 for j,(h,e)in enumerate(I.product((0,1),P))}
 C=[[A[0,f],A[1,f]]for f in sorted(E)]+[[A[0,min(E)]]];top=len(A)
 def e(u,v):return (u,v)if u<v else(v,u)
 def add(L,k,relation='atleast',require=None):
  nonlocal top
  Q=getattr(CardEnc,relation)(L,k,top_id=top);top=Q.nv
  if require is None:C.extend(Q.clauses)
  else:C.extend([-require,*r]for r in Q.clauses)
 for h in (0,1):
  add([A[h,p]for p in P],3*n-6,'equals')
  for v in V:add([A[h,e(v,u)]for u in V if v!=u],3)
  for p in P:
   a,b=p
   Z=[]
   for v in V:
    if v in p:continue
    top+=1;Z.append(top);C.extend(([-top,A[h,e(a,v)]],[-top,A[h,e(b,v)]]))
   add(Z,2,require=A[h,p])
 return top,C
def emit(output):
    p=Path(__file__).with_name('graph.json')
    d=json.loads(p.read_text())
    assert d['n']==29 and len(d['edges'])==160
    top, C=cnf(d)
    with output.open('w')as f:
        f.write(f'p cnf {top} {len(C)}\n')
        for c in C:f.write(' '.join(map(str,c))+' 0\n')
    digest=hashlib.sha256(output.read_bytes()).hexdigest()
    assert digest=='316c8b7e466e847613a95a5abfebb27a9c84766e8635f98269836162f9b2c47d'
    return C
if __name__=='__main__':
    import argparse
    a=argparse.ArgumentParser()
    a.add_argument('--output',type=Path,default=Path('completion.cnf'))
    a.add_argument('--proof',type=Path,default=Path('completion.drat'))
    a.add_argument('--emit-only',action='store_true')
    a.add_argument('--check-only',action='store_true')
    a.add_argument('--checker',default='drat-trim')
    p=a.parse_args()
    C=emit(p.output)
    print('CNF SHA256 verified; 172986 variables and 324557 clauses',flush=True)
    if p.emit_only:raise SystemExit
    if not p.check_only:
        with Solver(name='cadical195',bootstrap_with=C,with_proof=True)as s:
            assert s.solve() is False
            proof=s.get_proof();assert proof
            p.proof.write_text('\n'.join(proof)+'\n')
    r=subprocess.run([p.checker,str(p.output),str(p.proof)],capture_output=True,text=True)
    assert r.returncode==0 and 's VERIFIED' in r.stdout,r.stdout
    print('Independent DRAT check: VERIFIED.')
