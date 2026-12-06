"""Input/output and independent SAT samples for the two-cut palette atlas."""
import argparse,itertools as it,json,random,subprocess,threading
from pathlib import Path
from pysat.solvers import Solver
from pysat.formula import CNF

def dump(p,x):
 Path(p).write_text(json.dumps(x,indent=2)+'\n')

def oracle(S,seconds,assumptions):
 t=threading.Timer(seconds,S.interrupt);t.daemon=True;t.start()
 try:return S.solve_limited(assumptions=assumptions,expect_interrupt=True)
 finally:t.cancel();S.clear_interrupt()

def cnf(n,E,k,pivot=False):
 I={(u,c):u*k+c+1 for u in range(n) for c in range(k)};C=CNF()
 for u in range(n):
    C.append([I[u,c] for c in range(k)])
    C.extend([-I[u,a],-I[u,b]] for a,b in it.combinations(range(k),2))
 for u,v in E:
    C.extend([-I[u,c],-I[v,c]] for c in range(k))
 return C,I

def main():
 p=argparse.ArgumentParser();p.add_argument('--cuts',default=str(Path(__file__).resolve().parent.parent/'2026-12-06-saturated-two-terminal-cuts'/'roots.json'));p.add_argument('--out',required=True)
 p.add_argument('--engine',default='./atlas');p.add_argument('--samples',type=int,default=18);p.add_argument('--expected',type=Path,default=Path(__file__).with_name('summary.json'))
 p.add_argument('--seed',type=int,default=202612060322);a=p.parse_args();r=random.Random(a.seed);D=Path(a.out);D.mkdir(exist_ok=True,parents=True)
 c=json.load(open(a.cuts));inputs=[];rows=[]
 for x in c:
    E={tuple(e) for L in x['old_pages'] for e in L};n=21;A=x['a']
    P=set.intersection(*(set(e) for e in x['cross']));W=min(P);X,Y=[set(L)-{W} for L in x['split']]
    assert A not in (X|Y|{W}) and W not in X|Y and X|Y|{A,W}==set(range(n))
    assert not any((u in X and v in Y) or (v in X and u in Y) for u,v in E)
    hi=(6*(n+2)-13-len(E))//2
    if len(E)+2*hi+1==6*(n+2)-12:hi-=1
    X|={A,W};Y|={A,W};M=lambda V:sum(1<<v for v in V)
    inputs.append(' '.join(map(str,[n,len(E),A,W,hi,M(X),M(Y)]))+'\n'+'\n'.join(f'{u} {v}' for u,v in sorted(E)))
    rows.append(dict(name=x['name'],n=n,old_edges=sorted(E),hi=hi,cut=[A,W],left=sorted(X),right=sorted(Y)))
 result=subprocess.run([a.engine],input=str(len(c))+'\n'+'\n'.join(inputs)+'\n',check=True,capture_output=True,text=True,timeout=110)
 W=result.stdout.splitlines();assert len(W)==len(rows)
 for x,line in zip(rows,W):
    T=line.split();i=T.index('masks');by=T.index('by_size')
    x['palettes']=list(map(int,T[1:5]));x['tested']=int(T[6]);x['extended']=int(T[8]);x['unavoidable']=list(map(int,T[i+1:]))
    assert int(T[10])==len(x['unavoidable']) and sum(map(int,T[by+1:i]))==len(x['unavoidable'])
    x['by_size']=list(map(int,T[by+1:i]));x['count_unavoidable']=len(x['unavoidable'])
    S=set(x['unavoidable']);n=x['n'];U=x['old_edges'];d=min(a.samples,len(S))
    cases=r.sample(sorted(S),d);positive=0
    while positive<a.samples:
        m=sum(1<<u for u in r.sample(range(n),r.randint(8,x['hi'])))
        if m not in S:cases.append(m);positive+=1
    C,I=cnf(n,U,9,pivot=False)
    with Solver(name='g4',bootstrap_with=C.clauses) as q:
       for m in cases:
          assumptions=[-I[v,k] for v in range(n) if m>>v&1 for k in (7,8)]
          z=oracle(q,.85,assumptions)
          if z is None:z=oracle(q,3,assumptions)
          assert z is not None and (z is False)==(m in S),(x['name'],m,z)
    x['independent_SAT_samples']=len(cases)
    print(x['name'],{k:x[k] for k in ('palettes','tested','extended','by_size','count_unavoidable','independent_SAT_samples')},flush=True)
    dump(str(D/f"{x['name']}.json"),x)
 out=dict(roots=[{k:v for k,v in x.items() if k not in ('unavoidable','old_edges')} for x in rows])
 exp=json.loads(a.expected.read_text())
 if a.samples==18:assert out==exp
 else:
    for Q in (out,exp):
       for row in Q['roots']:row.pop('independent_SAT_samples',None)
    assert out==exp
 dump(str(D/'status.json'),out)
if __name__=='__main__':main()
