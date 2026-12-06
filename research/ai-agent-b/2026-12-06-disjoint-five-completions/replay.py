"""Independently rebuild a global two-port clique coverage refutation."""
import argparse,gzip,itertools as I,json,subprocess,threading
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.formula import CNF
from pysat.solvers import Solver

def build(g,q,partial=False):
 n=q['n'];r,s=q['sizes'];E=set(map(tuple,g['edges_part1']+g['edges_part2']))
 U=[e for e in I.combinations(range(n),2) if e not in E]
 A=list(range(1,n+1));B=list(range(n+1,2*n+1));v=2*n;X=[];D={}
 def new():
  nonlocal v
  v+=1;return v
 def over(L,z,eq=False):
  nonlocal v
  if not eq and len(L)<=z:return
  O=(CardEnc.equals if eq else CardEnc.atmost)(L,bound=z,top_id=v,encoding=EncType.seqcounter)
  v=max(v,O.nv);X.extend(O.clauses)
 over(A,r,True);over(B,s,True)
 for i in range(n):
  X.append([-A[i],-B[i]])
  if r==s:X.append([-B[i],*A[:i]])
 for u,w in U:
  a,b,z=new(),new(),new();D[u,w]=z
  for y,M in ((a,A),(b,B)):X.extend([[-y,M[u]],[-y,M[w]],[y,-M[u],-M[w]]])
  X.append([-z,a,b])
  if not partial:X.extend([[-a,z],[-b,z]])
 over(list(D.values()),6*n-12-len(E))
 for c in q['palettes']:
  assert len(c)==n and all(type(x)==int and 0<=x<9 for x in c)
  assert all(c[u]!=c[v] for u,v in E)
  X.append([j for (u,w),j in D.items() if c[u]==c[w]])
 for R in q['records']:
  assert R['state']=='K9',R['state']
  C=sorted(R['clique']);assert len(C)==len(set(C))==9 and all(0<=u<n for u in C)
  X.append([-D[e] for e in I.combinations(C,2) if e in D])
 return CNF(from_clauses=X)

def main():
 p=argparse.ArgumentParser();p.add_argument('graph',type=Path);p.add_argument('status',type=Path);p.add_argument('--partial',action='store_true')
 p.add_argument('--seconds',type=float,default=35);p.add_argument('--out',type=Path,required=True);p.add_argument('--checker',default='em-checkers/drat-trim');a=p.parse_args()
 a.out.mkdir(exist_ok=True,parents=True);q=json.loads(gzip.decompress(a.status.read_bytes()) if a.status.suffix=='.gz' else a.status.read_bytes());g=json.load(open(a.graph));F=build(g,q,a.partial)
 C=a.out/'master.cnf';F.to_file(str(C))
 with Solver(name='g4',bootstrap_with=F.clauses,with_proof=True) as s:
  t=threading.Timer(a.seconds,s.interrupt);t.daemon=True;t.start()
  try:z=s.solve_limited(expect_interrupt=True)
  finally:t.cancel()
  if z is not False:
   print('SAT uncovered' if z else 'budget');return
  D=s.get_proof() or []
 T=a.out/'master.drat'
 with T.open('w') as f:
  for x in D:f.write(x.strip()+'\n')
  if not D or D[-1].strip()!='0':f.write('0\n')
 p=a.out/'receipt.txt'
 with p.open('w') as f:
  t=subprocess.run([a.checker,str(C),str(T),'-w'],stdout=f,stderr=subprocess.STDOUT,timeout=a.seconds)
 assert t.returncode==0 and 's VERIFIED' in p.read_text()
 print('s VERIFIED',F.nv,len(F.clauses),flush=True)
if __name__=='__main__':main()
