"""Fresh two-indicator triangle encoding of a labelled saturated three-switch scope."""
import argparse
import hashlib
import itertools as it
import json
import subprocess
from pathlib import Path
from small_cycle_separator import scan, impose
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def build(m,E,A):
 W=sorted(E);I={e:i+1 for i,e in enumerate(W)}
 allT=[T for T in it.combinations(range(m),3) if all(e in E for e in it.combinations(T,2))]
 lid={(j,T):len(W)+2*i+j+1 for i,T in enumerate(allT) for j in (0,1)}
 top=len(W)+len(lid);C=[];C.append([I[0,m-1]])
 def card(J,k,lo=False,guard=None):
    nonlocal top
    if lo and len(J)<k:
       C.append([] if guard is None else [-guard]);return
    if not lo and len(J)<=k:return
    c=(CardEnc.atleast if lo else CardEnc.atmost)(J,k,top_id=top,encoding=EncType.seqcounter)
    C.extend(c.clauses if guard is None else [[-guard,*f] for f in c.clauses])
    top=max(top,c.nv)
 for j in (0,1):
    h=1-2*j
    card([h*I[e] for e in W],3*m-6)
    B={e:[] for e in W}
    for T in allT:
       q=lid[j,T]
       for e in it.combinations(T,2):
          B[e].append(q);C.append([-q,h*I[e]])
    for e,b in B.items():
       card(b,2)
       card(b,2,True,h*I[e])
    for v in range(m):card([h*I[e] for e in W if v in e],3,True)
 cut,V=scan(m,E,(m-1,),limit=A)
 assert cut is None
 top=impose(C,I,V)
 return top,C


def main():
 p=argparse.ArgumentParser();p.add_argument('--checker',required=True);p.add_argument('--out',required=True,type=Path)
 a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
 d=json.loads(Path(__file__).with_name('scopes.json').read_text())
 old={tuple(e) for e in d['old']};assert len(old)==99 and all(0<=u<v<21 for u,v in old)
 for z in d['scopes']:
    R={tuple(e) for e in z['removed']};A={tuple(e) for e in z['added']}
    assert len(R)==len(A)==3 and R<=old and not A&old
    E=(old-R)|A|{(u,21) for u in range(21)};assert len(E)==120
    top,C=build(22,E,27)
    assert (top,len(C))==(z['variables'],z['clauses'])
    out=a.out/str(z['index']);out.mkdir(exist_ok=True)
    dest=out/'input.cnf'
    dest.write_text(f'p cnf {top} {len(C)}\n'+''.join(' '.join(map(str,L))+' 0\n' for L in C))
    assert hashlib.sha256(dest.read_bytes()).hexdigest()==z['cnf_sha256']
    with Solver(name='g4',bootstrap_with=C,with_proof=True) as s:
       assert s.solve() is False
       proof=out/'proof.drat';proof.write_text('\n'.join(s.get_proof())+'\n')
    result=subprocess.run([a.checker,str(dest),str(proof)],text=True,capture_output=True,timeout=120)
    (out/'verify.log').write_text(result.stdout)
    assert 's VERIFIED' in result.stdout
    print(z['index'],top,len(C),'s VERIFIED',flush=True)
if __name__=='__main__':main()
