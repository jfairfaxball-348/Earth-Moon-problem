import argparse,hashlib,json,itertools as it,subprocess,threading
from pathlib import Path
from pysat.solvers import Solver
from verify_quad_bank_artifacts import verify

def main():
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--out',type=Path,required=True);p.add_argument('--drat',required=True);a=p.parse_args()
 q=json.loads(a.source.read_text());verify(q);n=q['n']
 E={tuple(e) for k in ('edges_part1','edges_part2') for e in q[k]}
 c=q['colouring'];assert len(c)==n and len(set(c))==8 and all(c[u]!=c[v] for u,v in E)
 k=7;x=lambda u,c:u*k+c+1
 C=[list(range(1+u*k,1+(u+1)*k)) for u in range(n)]
 C.extend([-x(u,i),-x(u,j)] for u in range(n) for i,j in it.combinations(range(k),2))
 C.extend([-x(u,i),-x(v,i)] for u,v in sorted(E) for i in range(k))
 a.out.mkdir(parents=True,exist_ok=True);f=a.out/'seven.cnf';p=a.out/'seven.drat'
 f.write_text(f'p cnf {n*k} {len(C)}\n'+''.join(' '.join(map(str,A))+' 0\n' for A in C))
 with Solver(name='g4',bootstrap_with=C,with_proof=True) as s:
    w=threading.Timer(18,s.interrupt);w.daemon=True;w.start()
    try:z=s.solve_limited(expect_interrupt=True)
    finally:w.cancel()
    assert z is False,z
    Q=s.get_proof()
 if not Q or Q[-1].strip()!='0':Q.append('0')
 p.write_text('\n'.join(Q)+'\n')
 z=subprocess.run([a.drat,str(f),str(p)],text=True,capture_output=True,timeout=18)
 assert z.returncode==0 and 's VERIFIED' in z.stdout
 print('n',n,'edges',len(E),'regular CNF',n*k,len(C),'sha256',hashlib.sha256(f.read_bytes()).hexdigest(),'chi 8 VERIFIED')
if __name__=='__main__':main()
