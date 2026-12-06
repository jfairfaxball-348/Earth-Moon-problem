"""Replay literal transports plus every palette/K9 subgraph cover."""
import argparse,gzip,itertools as I,json,subprocess,threading
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Solver
from verify_port_palette_sat import master
def ed(u,v):return min(u,v),max(u,v)
def text_cert(path):
 data=gzip.decompress(path.read_bytes()).decode('ascii').splitlines()
 n,k,m,p,r=map(int,data[0].split());assert n==38 and k==8 and m==193 and r==3489
 E={tuple(map(int,z.split())) for z in data[1:1+m]}
 want={tuple(sorted(map(int,z.split()[:k]))) for z in data[1+m+p:]}
 assert len(E)==m and len(want)==r and len(data)==1+m+p+r
 return n,k,E,want
def verify_groups(n,Hs,Cs,out,checker,limit,batch):
 out.mkdir(exist_ok=True,parents=True)
 for lower in range(0,len(Hs),batch):
  group=list(zip(Hs[lower:lower+batch],Cs[lower:lower+batch]));q=len(group);v=q;X=CNF();X.append(list(range(1,q+1)))
  root=out/f'batch-{lower:04}';root.mkdir(exist_ok=True)
  for i,(H,B) in enumerate(group,1):
   F,_=master(n,sorted(H),B['cliques'],B['palettes'])
   X.extend([[-i,*[(abs(a)+v)*(1 if a>0 else -1) for a in z]] for z in F.clauses])
   v+=len(H)
  C=root/'master.cnf';X.to_file(str(C))
  with Solver(name='g4',bootstrap_with=X.clauses,with_proof=True) as s:
   t=threading.Timer(limit,s.interrupt);t.start()
   try:b=s.solve_limited(expect_interrupt=True)
   finally:t.cancel()
   assert b is False,(lower,b)
   D=s.get_proof() or []
  q0=root/'master.drat'
  q0.write_text('\n'.join(D+([] if D and D[-1].strip()=='0' else ['0']))+'\n')
  r=subprocess.run([checker,str(C),str(q0),'-w'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=limit)
  (root/'receipt.txt').write_text(r.stdout)
  assert r.returncode==0 and 's VERIFIED' in r.stdout,lower
  print(f's VERIFIED {lower} {lower+q} vars={X.nv} clauses={len(X.clauses)}',flush=True)
def main():
 p=argparse.ArgumentParser();p.add_argument('full',type=Path);p.add_argument('augmentation',type=Path,nargs='+');p.add_argument('--out',type=Path,required=True);p.add_argument('--checker',default='em-checkers/drat-trim');p.add_argument('--each',type=float,default=32);p.add_argument('--batch',type=int,default=80);a=p.parse_args()
 n,k,E,expected=text_cert(a.full)
 bundles=[json.loads(gzip.decompress(x.read_bytes())) for x in a.augmentation]
 z=bundles[0];assert z['n']==n and z['port_size']==k and set(map(tuple,z['edges']))==E
 for q in bundles[1:]:
  assert set(q)=={'hosts'};z['hosts'].extend(q['hosts'])
 H=[]
 for b in z['hosts']:
  W=b['ports'];assert len(W)==len(set(W))==k and all(0<=x<n for x in W)
  H.append(E|set(I.combinations(sorted(W),2)))
 missing={tuple(sorted(s)) for s in z['unresolved']};assert missing<=expected
 want=expected-missing;seen=set()
 for r in z['cover']:
  S=tuple(r['ports']);X=E|set(I.combinations(S,2));q=r['host'];M=r.get('mapping',list(range(n)))
  assert S in want and S not in seen and len(M)==n and set(M)==set(range(n)) and 0<=q<len(H)
  assert {ed(M[u],M[v]) for u,v in X}<=H[q]
  seen.add(S)
 assert want==seen
 print('verified literal transports',len(seen),'open',len(missing),'hosts',len(H),flush=True)
 verify_groups(n,H,z['hosts'],a.out,a.checker,a.each,a.batch)
 print('augmentation ledger verified',len(seen),len(missing),flush=True)
if __name__=='__main__':main()
