"""Replay the compact K8 closure using verified separator cuts."""
import argparse,importlib.util,json,subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from pysat.formula import CNF
from pysat.solvers import Solver
base=Path(__file__).resolve().parent.parent
spec=importlib.util.spec_from_file_location('seven',base/'2026-12-06-compact-seven-augmentation'/'check11.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
class Master(mod.Master):
    def separators(self):
        # In a triangulation, deleting a set whose induced edges form a
        # forest leaves its graph connected. For both pages to triangulate
        # around two separated sides, the common boundary must contain
        # two edge-disjoint cycles.
        n=self.n;A=[0]*n
        for u,v in self.E:A[u]|=1<<v;A[v]|=1<<u
        full=(1<<n)-1;R=[[],[]]
        for S in range(full):
            W=S;c=0
            e=sum((A[u]&S).bit_count() for u in range(n) if S>>u&1)//2
            while W:
                Q=W&-W;W^=Q;c+=1
                while Q:
                    u=(Q&-Q).bit_length()-1;Q^=1<<u
                    K=A[u]&W;W^=K;Q|=K
            b=e-S.bit_count()+c
            if b<=1:R[b].append(S)
        for b in range(2):
            L=[];g=self.pool.id(('separator-deficit',b))
            self.card(list(self.X.values()),self.cap-(2-b),g=g)
            for S in sorted(R[b],key=lambda x:(-x.bit_count(),x)):
                if any(S&U==S for U in L):continue
                L.append(S)
                self.F.append([g,*[self.X[u,v] for u in range(n) if not (S>>u&1) for v in range(self.k)]])

def main():
    a=argparse.ArgumentParser();a.add_argument('checker',type=Path);t=a.parse_args()
    q=json.loads((base/'2026-12-06-eleven-label-nine-critical-control'/'control.json').read_text())
    E={tuple(e) for j in (1,2) for e in q[f'edges_part{j}']}
    assert q['n']==11 and len(E)==50
    P=mod.colours(11,E);assert len(P)==5
    M=Master(11,E,8,set(mod.clique(range(8))),P);M.separators()
    with Solver(name='g4',bootstrap_with=M.F,with_proof=True) as s:
        assert s.solve() is False
        Q=s.get_proof()
    if not Q or Q[-1].strip()!='0':Q.append('0')
    with TemporaryDirectory() as d:
        f=Path(d)/'case.cnf';g=Path(d)/'case.drat'
        CNF(from_clauses=M.F).to_file(str(f));g.write_text('\n'.join(Q)+'\n')
        r=subprocess.run([str(t.checker.resolve()),str(f),str(g)],capture_output=True,text=True,check=True)
        assert 's VERIFIED' in r.stdout
        print('Verified K8 closure:',len(M.F),'clauses')
if __name__=='__main__':main()
