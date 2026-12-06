"""Verify the exhaustive split ledger, then regenerate and check every master."""
import argparse,gzip,json,subprocess,threading
from pathlib import Path
from pysat.solvers import Solver
from replay_38_transfer import evidence,planar
def main():
 p=argparse.ArgumentParser();p.add_argument('archive',type=Path,nargs='+');p.add_argument('--out',required=True,type=Path);p.add_argument('--checker',default='em-checkers/drat-trim');p.add_argument('--each',type=int,default=24);a=p.parse_args()
 Q=[]
 for path in a.archive:
  with gzip.open(path,'rt') as f:Q.extend(json.load(f))
 assert len(Q)>=1
 g=Q[0]['root'];n=g['n'];assert n==38 and not Q[0]['moves']
 P=[set(map(tuple,g[f'edges_part{k}'])) for k in (1,2)]
 assert not P[0]&P[1] and sum(map(len,P))==193
 assert all(planar(n,W) for W in P)
 good={(j,e) for j in (0,1) for e in P[j] if planar(n,P[1-j]|{e})}
 H={}
 for q in Q[1:]:
  assert len(q['moves'])==1
  j,e=q['moves'][0];e=tuple(e)
  assert (j,e) in good and (j,e) not in H
  old=[F.copy() for F in P];old[j].remove(e);old[1-j].add(e)
  assert q['root']['n']==n and old==[set(map(tuple,q['root'][f'edges_part{k}'])) for k in (1,2)]
  H[j,e]=q
 assert set(H)==good
 print('split atlas',193,len(good),len(Q),flush=True)
 a.out.mkdir(exist_ok=True,parents=True)
 for i,q in enumerate(Q):
  r=q['certificate'];assert r['counts']=={'transfer_budget':0} and r['add_cap']==-1
  F=evidence(q['root'],r,original=P);o=a.out/f'case-{i:03}';o.mkdir(exist_ok=True);C=o/'master.cnf';F.to_file(str(C))
  with Solver(name='g4',bootstrap_with=F.clauses,with_proof=True) as s:
   t=threading.Timer(a.each,s.interrupt);t.start()
   try:b=s.solve_limited(expect_interrupt=True)
   finally:t.cancel()
   assert b is False,(i,b)
   Z=s.get_proof() or []
  D=o/'master.drat'
  with D.open('w') as stream:
   for c in Z:stream.write(c.strip()+'\n')
   if not Z or Z[-1].strip()!='0':stream.write('0\n')
  r0=subprocess.run([a.checker,str(C),str(D),'-w'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=a.each)
  (o/'receipt.txt').write_text(r0.stdout);assert r0.returncode==0 and 's VERIFIED' in r0.stdout,(i,r0.returncode)
  print(i,'s VERIFIED',F.nv,len(F.clauses),'cuts',len(r['cuts']),'palettes',len(r['palettes']),flush=True)
if __name__=='__main__':main()
