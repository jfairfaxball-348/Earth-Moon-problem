"""Finite externally replayed shape constraint on old four-cut frames."""
import argparse,base64,gzip,collections as co,itertools as it,json,random,subprocess,time
from pathlib import Path
import networkx as nx
from pysat.formula import CNF,IDPool
from pysat.solvers import Solver
from pysat.card import CardEnc,EncType
def e(u,v):return tuple(sorted((u,v)))
def es(W):return {e(*f)for f in W}
def K(W):return es(it.combinations(sorted(W),2))
def G(V,E):
 g=nx.Graph();g.add_nodes_from(V);g.add_edges_from(E);return g
V=list(range(10));pairs=[(5,8),(5,9),(6,8),(6,9)];F=K(V)-set(pairs)
def make(p1,p2,sides,cuts=()):
 R=[p1,p1,p2,p2];I=IDPool();D={f:I.id(f)for f in sorted(F)};cl=[]
 for j,(u,v) in enumerate(pairs):
  p=R[j];J={t:I.id((j,t))for t in V if t!=p};cl.extend([[J[u]],[-J[v]]])
  for (a,b),i in D.items():
   if p in (a,b):continue
   k=(1-2*sides[j])*i;cl.extend([[-k,-J[a],J[b]],[-k,J[a],-J[b]]])
 cl.extend(CardEnc.atmost(list(D.values()),24,vpool=I,encoding=EncType.seqcounter).clauses)
 cl.extend(CardEnc.atleast(list(D.values()),17,vpool=I,encoding=EncType.seqcounter).clauses)
 for j,W in cuts:cl.append([-(1-2*j)*D[e(*f)]for f in W])
 return D,cl
def proof(cl,O,tag,exe):
 cnf=O/(tag+'.cnf');pr=O/(tag+'.drat');CNF(from_clauses=cl).to_file(str(cnf))
 with Solver(name='g4',bootstrap_with=cl,with_proof=True) as s:
  assert s.solve() is False;D=s.get_proof()
 if not D or D[-1].strip()!='0':D=(D or [])+['0']
 pr.write_text('\n'.join(D)+'\n')
 q=subprocess.run([exe,str(cnf),str(pr)],capture_output=True,text=True,timeout=30)
 assert q.returncode==0 and 's VERIFIED'in q.stdout+q.stderr
def main():
 a=argparse.ArgumentParser();a.add_argument('--out',type=Path,required=True);a.add_argument('--drat',default='em-checkers/drat-trim');a.add_argument('--seconds',type=int,default=55);a.add_argument('--receipt',type=Path,default=Path(__file__).with_name('receipt.json.gz.b64'));A=a.parse_args()
 O=A.out;O.mkdir(exist_ok=True,parents=True);r=random.Random(190416);T=time.monotonic()+A.seconds;rows=[]
 if A.receipt:
  z=json.loads(gzip.decompress(base64.b64decode(A.receipt.read_text())))
  assert {(a,b,tuple(s))for a,b,s,_ in z}=={(0,b,m)for b in (0,1)for m in it.product((0,1),repeat=4)}
  for a,b,s,W in z:
   assert all(es(Q)<=F and j in (0,1) and not nx.check_planarity(G(V,Q))[0]for j,Q in W)
   D,C=make(a,b,s,W);proof(C,O,f'{a}-{b}-'+''.join(map(str,s)),A.drat)
  print('32 actual-cut formulas externally verified')
  return

if __name__=='__main__':main()
