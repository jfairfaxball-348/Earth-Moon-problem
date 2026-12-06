"""Check all feasible reciprocal transfers that are not both feasible individually."""
import argparse,gzip,json,subprocess,threading
from pathlib import Path
from pysat.solvers import Solver
from replay_38_transfer import evidence,planar
from fast_planarity import check as fast
def read(p):return json.loads(Path(p).read_text())
def page(z):return [set(map(tuple,z[f'edges_part{i}'])) for i in (1,2)]
def pack(a):
 root=read(a.root);n=root.get('n',root.get('num_vertices'));P=page(root);one={(j,tuple(e)) for [(j,e)] in read(a.single)}
 R=[]
 for dat in read(a.run/'status.json'):
  moves=tuple((j,tuple(e)) for j,e in dat['moves'])
  if all(x in one for x in moves):continue
  assert len(moves)==2 and {j for j,_ in moves}=={0,1} and dat['state']=='closed'
  src=a.run/f"case-{dat['index']:04}";q=read(src/'root.json');r=read(src/'status.json');assert r['state']=='closed'
  H=page(q);assert H[0]|H[1]==P[0]|P[1]
  F,b=evidence(q,r,plane=lambda n,E:fast(range(n),sorted(E)),validate=False,with_offset=True)
  N=len(F.clauses)-b;ids=[F.nv+j+1 for j in range(N)]
  with Solver(name='cadical195',bootstrap_with=F.clauses[:b]) as s:
   for x,C in zip(ids,F.clauses[b:]):s.add_clause([-x,*C])
   assert not s.solve(assumptions=ids),dat
   J=set(s.get_core() or [])
  v=len(r['cuts'])
  R.append(dict(moves=moves,counts=dict(transfer_budget=0),add_cap=-1,cuts=[C for i,C in enumerate(r['cuts']) if ids[i] in J],palettes=[C for i,C in enumerate(r['palettes']) if ids[i+v] in J]))
  print('core',dat['index'],len(R[-1]['cuts']),len(R[-1]['palettes']),flush=True)
 assert len(R)==15
 a.out.parent.mkdir(exist_ok=True,parents=True)
 with gzip.GzipFile(a.out,'wb',mtime=0) as f:f.write(json.dumps(dict(root=dict(n=n,edges_part1=sorted(P[0]),edges_part2=sorted(P[1])),cases=R),separators=(',',':')).encode())
def check(a):
 Z=[json.loads(gzip.decompress(v.read_bytes())) for v in a.archive];z=Z[0]
 for q0 in Z[1:]:assert set(q0)=={'cases'};z['cases'].extend(q0['cases'])
 q=z['root'];n=q['n'];P=page(q);assert n==38 and sum(map(len,P))==193 and not P[0]&P[1] and all(planar(n,H) for H in P)
 one=[{e for e in P[j] if planar(n,P[j^1]|{e})} for j in (0,1)];S=set();both_bad=0
 for e in P[0]:
  for f in P[1]:
   if e in one[0] and f in one[1]:continue
   if planar(n,P[0]-{e}|{f}) and planar(n,P[1]-{f}|{e}):
    S.add((e,f));both_bad+=int(e not in one[0] and f not in one[1])
 print('coupled atlas',len(S),'neither individually feasible',both_bad,flush=True)
 kept=set()
 for i,q in enumerate(z['cases']):
  M={j:tuple(e) for j,e in q['moves']};assert len(q['moves'])==2 and set(M)=={0,1};e,f=M[0],M[1];assert (e,f) in S and (e,f) not in kept;kept.add((e,f))
  assert q['counts']=={'transfer_budget':0} and q['add_cap']==-1
  r=dict(n=n,edges_part1=sorted(P[0]-{e}|{f}),edges_part2=sorted(P[1]-{f}|{e}))
  F=evidence(r,q,original=P);o=a.out/f'case-{i:03}';o.mkdir(exist_ok=True,parents=True);C=o/'master.cnf';F.to_file(str(C))
  with Solver(name='g4',bootstrap_with=F.clauses,with_proof=True) as s:
   t=threading.Timer(a.each,s.interrupt);t.start()
   try:b=s.solve_limited(expect_interrupt=True)
   finally:t.cancel()
   assert b is False,(e,f,b)
   D=s.get_proof() or []
  p=o/'master.drat';p.write_text('\n'.join(D+([] if D and D[-1].strip()=='0' else ['0']))+'\n')
  r=subprocess.run([a.checker,str(C),str(p),'-w'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=a.each)
  (o/'receipt.txt').write_text(r.stdout)
  assert r.returncode==0 and 's VERIFIED' in r.stdout,i
  print('s VERIFIED',i,e,f,F.nv,len(F.clauses),flush=True)
 assert kept==S
 print('verified coupled transfers',len(kept),flush=True)
def main():
 p=argparse.ArgumentParser();z=p.add_subparsers(dest='mode',required=True)
 a=z.add_parser('pack');a.add_argument('root',type=Path);a.add_argument('--single',type=Path,required=True);a.add_argument('--run',type=Path,required=True);a.add_argument('--out',type=Path,required=True)
 a=z.add_parser('check');a.add_argument('archive',type=Path,nargs='+');a.add_argument('--out',type=Path,required=True);a.add_argument('--checker',default='em-checkers/drat-trim');a.add_argument('--each',type=float,default=25)
 a=p.parse_args();(pack if a.mode=='pack' else check)(a)
if __name__=='__main__':main()
