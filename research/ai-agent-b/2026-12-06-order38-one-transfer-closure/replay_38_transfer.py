"""Regenerate an extension master with independent literal certificates."""
import argparse,collections,functools,gzip,itertools as I,json,subprocess,time
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.formula import CNF
from pysat.solvers import Solver

def g(n,E):
 H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(sorted(E));return H
@functools.lru_cache(maxsize=50000)
def _planar(n,E):return nx.check_planarity(g(n,E))[0]
def planar(n,E):return _planar(n,frozenset(E))
def evidence(root,r,*,plane=planar,validate=True,with_offset=False,original=None):
 n=root['n'];P=[set(map(tuple,root[f'edges_part{i}'])) for i in (1,2)];E=P[0]|P[1]
 assert not P[0]&P[1] and all(plane(n,X) for X in P)
 d=r['counts']['transfer_budget'];cap=r['add_cap'];O={};L=[{},{}];fixed=[set(),set()];C=[];v=0;flip=[]
 def new():
  nonlocal v
  v+=1;return v
 def atmost(A,b):
  nonlocal v
  if b<0:C.append([]);return
  if b>=len(A):return
  q=CardEnc.atmost(A,bound=b,top_id=v,encoding=EncType.seqcounter);v=max(v,q.nv);C.extend(q.clauses)
 for j,W in enumerate(P):
  for e in sorted(W):
   if d and not (r['counts'].get('individual_flip_filter') and not plane(n,P[1-j]|{e})):
    x=new();flip.append(x);L[j][e]=-x;L[1-j][e]=x
   else:fixed[j].add(e)
 for e in I.combinations(range(n),2):
  if e in E:continue
  h=[]
  for j in (0,1):
   if not d and not plane(n,P[j]|{e}):continue
   L[j][e]=new();h.append(L[j][e])
  if h:O[e]=h
  if len(h)==2:C.append([-a for a in h])
 for j,W in enumerate(L):atmost(list(W.values()),3*n-6-len(fixed[j]))
 atmost(flip,d)
 if cap>=0:atmost([w for v0 in O.values() for w in v0],cap)
 offset=len(C)
 for q in r['cuts']:
  j=q['page'];assert j in (0,1)
  if q['kind']=='base-pair':
   A=set(map(tuple,q['added']));assert d==0 and len(A)==2 and A<=set(L[j])
   if validate:
    B=original[j] if original and original[j]<=P[j] else P[j]
    assert not plane(n,B|A) or B!=P[j] and not plane(n,P[j]|A)
   C.append([-L[j][e] for e in sorted(A)])
  elif q['kind']=='single-move-pair':
   k=q['from_page'];f=tuple(q['move']);e=tuple(q['added'])
   assert d==1 and k in (0,1) and f in P[k] and L[1-k][f] in flip and e in L[j] and e not in E
   H=P[j]|{f} if j!=k else P[j]-{f}
   assert not validate or not plane(n,H|{e})
   C.append([-L[1-k][f],-L[j][e]])
  else:
   F=set(map(tuple,q['edges']));assert F<=set(L[j])|fixed[j] and (not validate or not plane(n,F))
   C.append([-L[j][e] for e in sorted(F) if e in L[j]])
 for p in r['palettes']:
  assert len(p)==n and all(type(x)==int and 0<=x<9 for x in p)
  assert all(p[x]!=p[y] for x,y in E)
  C.append([w for e,Z in O.items() if p[e[0]]==p[e[1]] for w in Z])
 result=CNF(from_clauses=C)
 return (result,offset) if with_offset else result

def main():
 p=argparse.ArgumentParser();p.add_argument('scope',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--checker',default='em-checkers/drat-trim')
 p.add_argument('--check-seconds',type=int,default=110);a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
 q=json.loads((a.scope/'root.json').read_text());r=json.loads((a.scope/'status.json').read_text())
 C=evidence(q,r);F=a.out/'replay.cnf';C.to_file(str(F));print(C.nv,len(C.clauses),flush=True)
 with Solver(name='g4',bootstrap_with=C.clauses,with_proof=True) as s:
  assert not s.solve();D=s.get_proof() or []
 d=a.out/'replay.drat'
 with d.open('w') as f:
  for x in D:f.write(x.strip()+'\n')
  if not D or D[-1].strip()!='0':f.write('0\n')
 p=a.out/'receipt.txt'
 with p.open('w') as f:
  t=subprocess.run([a.checker,str(F),str(d),'-w'],stdout=f,stderr=subprocess.STDOUT,timeout=a.check_seconds)
 assert t.returncode==0 and 's VERIFIED' in p.read_text()
 print('s VERIFIED',a.scope)
if __name__=='__main__':main()
