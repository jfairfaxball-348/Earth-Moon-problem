"""Independently check labelled nine-chromatic two-planar-page seed graphs."""
import argparse,gzip,itertools as I,json,subprocess,threading
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
def main():
 p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--checker',default='em-checkers/drat-trim');p.add_argument('--seconds',type=int,default=45);a=p.parse_args()
 R=json.loads(gzip.decompress(a.data.read_bytes()));a.out.mkdir(exist_ok=True,parents=True)
 old=[]
 for i,q in enumerate(R):
  n=q['n'];P=[set(map(tuple,q[f'edges_part{k}'])) for k in (1,2)];E=P[0]|P[1]
  assert not P[0]&P[1] and all(0<=u<v<n for u,v in E)
  def graph(L):
   G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(L));return G
  G=graph(E)
  assert all(nx.check_planarity(graph(L))[0] for L in P)
  assert all(not nx.is_isomorphic(G,H) for H in old)
  old.append(G)
  c=q['colouring9'];assert len(c)==n and set(c)==set(range(9)) and all(c[u]!=c[v] for u,v in E)
  # Global colour symmetry permits an arbitrary actual clique to be pinned.
  pin=sorted(max(nx.find_cliques(G),key=len))[:8];assert all(e in E for e in I.combinations(pin,2))
  v=lambda u,i:8*u+i+1
  F=[[v(u,i) for i in range(8)] for u in range(n)]
  F+=[[-v(u,i),-v(u,j)] for u in range(n) for i,j in I.combinations(range(8),2)]
  F+=[[-v(u,i),-v(w,i)] for u,w in sorted(E) for i in range(8)]
  F+=[[v(u,i)] for i,u in enumerate(pin)]
  o=a.out/f'graph-{i:03}';o.mkdir(exist_ok=True);C=o/'no-eight.cnf'
  with C.open('w') as stream:
   stream.write(f'p cnf {8*n} {len(F)}\n')
   for f in F:stream.write(' '.join(map(str,f))+' 0\n')
  with Solver(name='g4',bootstrap_with=F,with_proof=True) as s:
   t=threading.Timer(a.seconds,s.interrupt);t.start()
   try:r=s.solve_limited(expect_interrupt=True)
   finally:t.cancel()
   assert r is False,(i,r);D=s.get_proof() or []
  z=o/'no-eight.drat';z.write_text('\n'.join(D+([] if D and D[-1].strip()=='0' else ['0']))+'\n')
  t=subprocess.run([a.checker,str(C),str(z),'-w'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=a.seconds)
  (o/'receipt.txt').write_text(t.stdout)
  assert t.returncode==0 and 's VERIFIED' in t.stdout,i
  print('s VERIFIED exact nine',i,n,len(E),flush=True)
if __name__=='__main__':main()
