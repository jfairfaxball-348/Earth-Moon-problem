"""Independent labelled page check and exact chromatic certificate."""
import argparse,hashlib,itertools as it,json,subprocess,threading
from pathlib import Path
from pysat.solvers import Solver
from verify_quad_bank_artifacts import rotation,diag_placement
import networkx as nx

def main():
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--out',type=Path,required=True)
 p.add_argument('--k',type=int,required=True);p.add_argument('--seconds',type=float,default=80);p.add_argument('--drat',default='./em-checkers/drat-trim');a=p.parse_args()
 q=json.loads(a.source.read_text());n=q['n'];k=a.k;R=[set(map(tuple,q[g])) for g in ('edges_part1','edges_part2')]
 E=R[0]|R[1];assert not R[0]&R[1] and all(0<=u<v<n for u,v in E)
 if all(x in q for x in ('quad_faces1','quad_faces2')):
    F=[q[x] for x in ('quad_faces1','quad_faces2')]
    for j in (0,1):
       z=rotation(F[j],list(range(n)));diag_placement(F[j],R[j]-z);assert len(z)==2*n-4
 else:
    assert all(nx.check_planarity(nx.Graph(W))[0] for W in R)
 c=q.get(f'colouring{k}',q.get('proper_colour',q.get('colouring')))
 assert c is not None and len(c)==n and len(set(c))<=k and all(c[u]!=c[v] for u,v in E)
 a.out.mkdir(parents=True,exist_ok=True)
 # Prefer an elementary independent-set lower bound if possible.
 m=(n-1)//(k-1)+1
 Q=[set() for _ in range(n)]
 for u,v in E:Q[u].add(v);Q[v].add(u)
 def independent(A,left):
    if not left:return ()
    if len(A)<left:return None
    for i,v in enumerate(A):
        z=independent([w for w in A[i+1:] if w not in Q[v]],left-1)
        if z is not None:return (v,*z)
    return None
 if independent(list(range(n)),m) is None:
    print(f'chi {k} VERIFIED: planar pages {len(R[0])}/{len(R[1])}; no independent set of size {m}');return
 h=k-1;x=lambda v,i:v*h+i+1
 C=[[x(v,i) for i in range(h)] for v in range(n)]
 C.extend([-x(v,i),-x(v,j)] for v in range(n) for i,j in it.combinations(range(h),2))
 C.extend([-x(u,i),-x(v,i)] for u,v in sorted(E) for i in range(h))
 f=a.out/'lower.cnf';p=a.out/'proof.drat'
 f.write_text(f'p cnf {n*h} {len(C)}\n'+''.join(' '.join(map(str,L))+' 0\n' for L in C))
 with Solver(name='g4',bootstrap_with=C,with_proof=True) as S:
    t=threading.Timer(a.seconds,S.interrupt);t.daemon=True;t.start()
    try:z=S.solve_limited(expect_interrupt=True)
    finally:t.cancel()
    assert z is False,z
    Q=S.get_proof()
 if not Q or Q[-1].strip()!='0':Q.append('0')
 p.write_text('\n'.join(Q)+'\n')
 Z=subprocess.run([a.drat,str(f),str(p)],capture_output=True,text=True,timeout=a.seconds)
 (a.out/'verifier.txt').write_text(Z.stdout+Z.stderr)
 assert Z.returncode==0 and 's VERIFIED' in Z.stdout
 print(f'chi {k} VERIFIED: {n} vertices {len(E)} edges; {n*h} variables {len(C)} clauses; '+hashlib.sha256(f.read_bytes()).hexdigest())
if __name__=='__main__':main()
