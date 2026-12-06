"""Independent necessary-CNF reconstruction for the root01 triple closure."""
import argparse,itertools as it,collections,json,time,threading,subprocess
from pathlib import Path
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def formula(z,allowed,cover=True):
    h=z['root'];n=21
    E={tuple(e) for W in h['old_pages'] for e in W}
    assert len(E)==99
    V=sorted(it.combinations(range(n),2));I={e:i+1 for i,e in enumerate(V)};C=[];top=len(I)
    def card(W,k,low=False,guard=None):
       nonlocal top
       if (low and k<=0) or (not low and k>=len(W)):return
       if k<0 or k>len(W):C.append([] if guard is None else [-guard]);return
       F=(CardEnc.atleast if low else CardEnc.atmost)(W,k,top_id=top,encoding=EncType.seqcounter)
       top=max(top,F.nv);C.extend(F.clauses if guard is None else [[-guard,*R] for R in F.clauses])
    O=[-I[e] for e in sorted(E)];A=[I[e] for e in V if e not in E]
    for W in (O,A):card(W,3);card(W,3,True)
    for S in it.combinations(range(n),8):
       W=list(it.combinations(S,2))
       if sum(e not in E for e in W)<=3:C.append([-I[e] for e in W])
    a=h['a'];b=min(set.intersection(*(set(e) for e in h['cross'])));X,Y=map(set,h['split']);X-={a,b};Y-={a,b}
    assert X|Y==set(range(n))-{a,b} and not X&Y
    cross={e for e in I if (e[0] in X and e[1] in Y) or (e[1] in X and e[0] in Y)}
    assert not cross&E
    for p in z['palettes']:
       assert len(p)==n and all(0<=v<8 for v in p)
       anchors={p[a],p[b]}
       C.append([I[e] for e in V if p[e[0]]==p[e[1]] and (e not in cross or p[e[0]] in anchors)])
    for X,Y in z['vertex_cuts']:
       X,Y=set(X),set(Y);assert X and Y and not X&Y and 18<=len(X|Y)<=21
       C.append([I[e] for e in V if (e[0] in X and e[1] in Y) or (e[1] in X and e[0] in Y)])
    for P in it.combinations([e for e in V if e not in E],3):
       q=allowed.get(P)
       if q is None:C.append([-I[e] for e in P])
       else:
          for e in q:assert e in E;C.append([-I[u] for u in P]+[-I[e]])
    for u in range(n):card([i for e,i in I.items() if u in e],5,True)
    if cover:
       H=collections.defaultdict(list)
       for k in it.combinations(range(n+1),3):
          top+=1
          for e in it.combinations(k,2):
             H[e].append(top)
             if e in I:C.append([-top,I[e]])
       for e in sorted(H):
          card(H[e],2);card(H[e],2,True,I.get(e))
    return top,C

def main():
 p=argparse.ArgumentParser();p.add_argument('--ledger',required=True,type=Path);p.add_argument('--predeck',required=True,type=Path)
 p.add_argument('--out',required=True,type=Path);p.add_argument('--seconds',type=float,default=58)
 p.add_argument('--without-cover',action='store_true');p.add_argument('--checker',default='./em-checkers/drat-trim')
 a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True);z=json.loads(a.ledger.read_text())
 assert z['state']=='closed' and z['root']['name'] in ('root-00','root-01') and not z['unknowns'] and not z['other_geometry']
 allowed={}
 for l in a.predeck.read_text().splitlines():
    x,a1,y,b,u,v,k,*G=map(int,l.split())
    assert len(G)==2*k
    allowed[((x,a1),(y,b),(u,v))]=list(zip(G[::2],G[1::2]))
 assert len(allowed) in (43694,44434)
 top,C=formula(z,allowed,not a.without_cover)
 f=a.out/'independent.cnf';f.write_text(f'p cnf {top} {len(C)}\n'+''.join(' '.join(map(str,W))+' 0\n' for W in C))
 print('fresh ordinary CNF',top,len(C),flush=True)
 with Solver(name='g4',bootstrap_with=C,with_proof=True) as D:
    w=threading.Timer(a.seconds,D.interrupt);w.daemon=True;w.start()
    try:q=D.solve_limited(expect_interrupt=True)
    finally:w.cancel()
    if q is not False:print('not independently closed',q);return
    proof=a.out/'proof.drat';V=D.get_proof()
    if not V or V[-1].strip()!='0':V.append('0')
    proof.write_text('\n'.join(V)+'\n')
 r=subprocess.run([a.checker,str(f),str(proof)],text=True,capture_output=True,timeout=45)
 w=r.stdout+r.stderr;(a.out/'verify.log').write_text(w)
 print('s VERIFIED' if 's VERIFIED' in w else 'checker rejected',flush=True)
if __name__=='__main__':main()
