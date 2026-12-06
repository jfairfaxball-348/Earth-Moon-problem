"""Independent SAT replay of a literal K9/palette cover of one labelled host."""
import argparse,itertools as I,json,subprocess,threading
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Solver
def master(n,edges,cliques,palettes):
 E=set(map(tuple,edges));assert len(E)==len(edges) and all(0<=u<v<n for u,v in E)
 D={e:i+1 for i,e in enumerate(sorted(E))}
 F=[]
 for C in cliques:
  assert len(C)==len(set(C))==9 and all(0<=u<n for u in C)
  F.append([D[e] for e in I.combinations(sorted(C),2)])
 for p in palettes:
  assert len(p)==n and all(type(i)==int and 0<=i<9 for i in p)
  F.append([-w for (u,v),w in D.items() if p[u]==p[v]])
 return CNF(from_clauses=F),D
def main():
 p=argparse.ArgumentParser();p.add_argument('host',type=Path);p.add_argument('cover',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=35);p.add_argument('--checker',default='em-checkers/drat-trim');a=p.parse_args()
 q=json.loads(a.host.read_text());s=json.loads(a.cover.read_text());a.out.mkdir(exist_ok=True,parents=True)
 F,D=master(q['n'],q['edges'],s['cliques'],s['palettes'])
 C=a.out/'master.cnf';F.to_file(str(C))
 with Solver(name='g4',bootstrap_with=F.clauses,with_proof=True) as z:
  t=threading.Timer(a.seconds,z.interrupt);t.start()
  try:b=z.solve_limited(expect_interrupt=True)
  finally:t.cancel()
  if b is not False:
   if b is True:
    X=set(z.get_model());E=[e for e,w in D.items() if w not in X]
    (a.out/'coverage-remainder.json').write_text(json.dumps(dict(n=q['n'],edges=E))+'\n')
   print('unverified',b);return
  R=z.get_proof() or []
 T=a.out/'master.drat'
 with T.open('w') as f:
  for r in R:f.write(r.strip()+'\n')
  if not R or R[-1].strip()!='0':f.write('0\n')
 x=subprocess.run([a.checker,str(C),str(T),'-w'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=a.seconds)
 (a.out/'receipt.txt').write_text(x.stdout);assert x.returncode==0 and 's VERIFIED' in x.stdout
 print('s VERIFIED',F.nv,len(F.clauses))
if __name__=='__main__':main()
