"""Portable proof of every labelled scope via literal twin orbits and a shared DRAT master."""
import argparse,collections,gzip,itertools as I,json,math,subprocess,threading
from pathlib import Path
from pysat.formula import CNF
from pysat.solvers import Solver
from verify import clashes,edge,orbit_choices

def family(d):
 n=d['n'];k=d['port_size'];E=set(map(tuple,d['edges']))
 assert len(E)==len(d['edges']) and all(0<=u<v<n for u,v in E)
 G=d['groups'];assert sorted(u for S in G for u in S)==list(range(n))
 N={u:{v for v in range(n) if edge(u,v) in E} for u in range(n)}
 for S in G:
  for u,v in I.combinations(S,2):assert N[u]-{v}==N[v]-{u}
 f=CNF();H=[];K=len(d['host_proofs']);f.append(list(range(1,K+1)));base=K
 for j,r in enumerate(d['host_proofs'],1):
  S=r['ports'];assert len(S)==len(set(S))==k and all(0<=u<n for u in S)
  F=E|set(I.combinations(sorted(S),2));H.append(F)
  v={e:base+i for i,e in enumerate(sorted(F),1)};base+=len(F)
  for z in r['cliques']:
   assert len(z)==len(set(z))==9 and all(0<=u<n for u in z)
   f.append([-j,*[v[e] for e in I.combinations(sorted(z),2)]])
  for c in r['palettes']:f.append([-j,*[-v[e] for e in sorted(clashes(n,F,c))]])
 R={}
 for q in d['transport']:
  S=tuple(q['ports']);i=q['host'];assert len(S)==len(set(S))==k and tuple(sorted(S))==S and all(0<=u<n for u in S) and 0<=i<K and S not in R
  m=q.get('mapping',list(range(n)));assert set(m)==set(range(n)) and len(m)==n
  F=E|set(I.combinations(S,2))
  assert {edge(m[u],m[v]) for u,v in F}<=H[i];R[S]=m!=list(range(n))
 P=d['rainbow_palettes'];M=collections.defaultdict(int);C=collections.Counter()
 for j,c in enumerate(P):
  assert not clashes(n,E,c)
  for e in I.combinations(range(n),2):
   if c[e[0]]==c[e[1]]:M[e]|=1<<j
 full=(1<<len(P))-1
 for S,w in orbit_choices(n,k,G):
  m=0
  for e in I.combinations(S,2):m|=M[e]
  if m!=full:assert S not in R;C['rainbow']+=w
  else:C['relabelled' if R.pop(S) else 'literal']+=w
 assert not R and sum(C.values())==math.comb(n,k) and d['counts']==dict(C)
 print(n,k,dict(C),'host proofs:',K,flush=True)
 return f
def main():
 p=argparse.ArgumentParser();p.add_argument('archive',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--seconds',type=float,default=45);p.add_argument('--checker',default='em-checkers/drat-trim');a=p.parse_args()
 with gzip.open(a.archive,'rt') as z:F=family(json.load(z))
 a.out.mkdir(exist_ok=True,parents=True);C=a.out/'master.cnf';F.to_file(str(C))
 with Solver(name='g4',bootstrap_with=F.clauses,with_proof=True) as s:
  t=threading.Timer(a.seconds,s.interrupt);t.start()
  try:b=s.solve_limited(expect_interrupt=True)
  finally:t.cancel()
  assert b is False,b
  D=s.get_proof() or []
 q=a.out/'master.drat'
 with q.open('w') as o:
  for x in D:o.write(x.strip()+'\n')
  if not D or D[-1].strip()!='0':o.write('0\n')
 r=subprocess.run([a.checker,str(C),str(q),'-w'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=a.seconds)
 (a.out/'receipt.txt').write_text(r.stdout);assert r.returncode==0 and 's VERIFIED' in r.stdout
 print('s VERIFIED',F.nv,len(F.clauses),flush=True)
if __name__=='__main__':main()
