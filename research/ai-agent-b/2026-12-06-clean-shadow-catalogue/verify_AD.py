"""Independent two-indicator face/gap formula and external DRAT replay."""
import argparse,itertools as it,json,subprocess,hashlib,threading,time
from pathlib import Path
from collections import defaultdict
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
from local_formula_inputs import permits,FAMILIES,mk

def formula(n,E,literal):
 Z=sorted(E);I={e:i+1 for i,e in enumerate(Z)};t=len(Z);F=defaultdict(list);G=[];C=[[I[Z[0]]]]
 slack=6*n-12-len(E)
 def fresh():
    nonlocal t
    t+=1;return t
 def card(L,b,low=False,cond=None):
    nonlocal t
    if low and b>len(L) or not low and b<0:
       C.append([-cond] if cond else []);return
    if low and b<=0 or not low and b>=len(L):return
    X=(CardEnc.atleast if low else CardEnc.atmost)(L,b,top_id=t,encoding=EncType.seqcounter)
    t=max(t,X.nv);C.extend(X.clauses if cond is None else [[-cond,*A] for A in X.clauses])
 for j in (0,1):
    s=1-2*j
    card([s*I[e] for e in Z],3*n-6)
    for B in it.combinations(range(n),3):
       P=list(it.combinations(B,2))
       if not all(e in E for e in P):continue
       x=fresh()
       for e in P:
          F[j,e].append(x);C.append([-x,s*I[e]])
    for e in Z:
       L=F[j,e]
       if slack:
          a,b=fresh(),fresh()
          G.extend((a,b));C.extend(([-a,s*I[e]],[-b,a]));L=[*L,a,b]
       card(L,2);card(L,2,True,s*I[e])
    for v in range(n):card([s*I[e] for e in Z if v in e],3-slack,True)
 if slack:card(G,4*slack)
 P=permits(n,E,I,C)
 for j,L in literal:
    M={tuple(e) for e in L};assert M<=E and j in (0,1)
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(M);assert not nx.check_planarity(G)[0]
    C.append([(2*j-1)*I[e] for e in sorted(M)])
 return max(abs(v) for A in C for v in A),C,P

def main():
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True)
 p.add_argument('--seconds',type=float,default=244);p.add_argument('--each',type=float,default=52);p.add_argument('--drat',default='./em-checkers/drat-trim')
 a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);T=time.monotonic()+a.seconds;R=[]
 expected={q['family']:q for q in json.loads(Path(__file__).with_name('saturated-replays.json').read_text())}
 for name,W in FAMILIES.items():
    if name.startswith('C-'):continue
    if time.monotonic()>T-5:break
    n,E=mk(W)
    cap=min(a.each,T-time.monotonic()-3);k,C,A=formula(n,E,[]);o=a.out/name;o.mkdir(exist_ok=True)
    f=o/'input.cnf';f.write_text(f'p cnf {k} {len(C)}\n'+''.join(' '.join(map(str,L))+' 0\n' for L in C))
    D=dict(family=name,n=n,edges=len(E),cnf=k,clauses=len(C),automorphisms=len(A),sha=hashlib.sha256(f.read_bytes()).hexdigest())
    assert D['sha']==expected[name]['sha'] and D['clauses']==expected[name]['clauses']
    with Solver(name='g4',bootstrap_with=C,with_proof=True) as s:
       w=threading.Timer(cap,s.interrupt);w.daemon=True;w.start()
       try:q=s.solve_limited(expect_interrupt=True)
       finally:w.cancel()
       if q is False:
          proof=o/'proof.drat';Z=s.get_proof()
          if not Z or Z[-1].strip()!='0':Z.append('0')
          proof.write_text('\n'.join(Z)+'\n')
       else:
          D['state']='unknown' if q is None else 'alternative-formula-sat';R.append(D);print(D,flush=True);continue
    try:
       c=subprocess.run([a.drat,str(f),str(proof)],text=True,capture_output=True,timeout=max(4,min(65,T-time.monotonic())))
       s=c.stdout+c.stderr;(o/'verify.log').write_text(s);D['state']='verified' if 's VERIFIED' in s else 'checker-error'
    except subprocess.TimeoutExpired:D['state']='checker-timeout'
    R.append(D);print(D,flush=True)
    (a.out/'status.json').write_text(json.dumps(R,indent=2)+'\n')
 (a.out/'status.json').write_text(json.dumps(R,indent=2)+'\n')
 assert len(R)==3 and all(x['state']=='verified' for x in R)
if __name__=='__main__':main()
