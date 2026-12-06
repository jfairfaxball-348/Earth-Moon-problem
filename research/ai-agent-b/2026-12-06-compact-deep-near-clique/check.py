"""Replay ten four-edge cases and the two nine-edge exceptional shapes."""
import argparse,itertools,json,subprocess,importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory
import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver
p=Path(__file__).resolve().parent;root=p.parent
spec=importlib.util.spec_from_file_location('near',root/'2026-12-06-compact-twentyone-near-clique'/'check.py')
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
class Master(mod.Master):
    def small_surplus(self):
        # The old-singleton cap leaves two colours at every new vertex
        # for every old palette. Precolour <=2 surplus vertices, then
        # exactly degree lists remain on the non-surplus vertices.
        g=nx.Graph();g.add_nodes_from(range(self.k));g.add_edges_from(self.H)
        W=[]
        for j,l in enumerate(self.lower):
            a=self.pool.id(('surplus',j));W.append(a)
            C=[self.X[u,j] for u in range(self.n)]
            self.card(C,l+1,atleast=True,g=a);self.card(C,l,g=-a)
        good=0;possible=0
        for s in range(self.extra+1):
            for A in itertools.combinations(range(self.k),s):
                possible+=1;T=g.subgraph(set(g)-set(A))
                def extendible(U):
                    for B in nx.biconnected_components(T.subgraph(U)):
                        h=T.subgraph(B);t=len(B)
                        if h.number_of_edges()!=t*(t-1)//2 and not(t%2 and all(d==2 for v,d in h.degree())):
                            return True
                    return False
                if all(extendible(U) for U in nx.connected_components(T)):
                    self.F.append([-w if j in A else w for j,w in enumerate(W)])
                    good+=1
        self.surplus_stats=(good,possible)
        if good==possible:self.F.append([])

def main():
    ap=argparse.ArgumentParser();ap.add_argument('checker',type=Path);ap.add_argument('--pick',type=int);a=ap.parse_args()
    q=json.loads((root/'2026-12-06-compact-nine-colour-control'/'control.json').read_text())
    E={tuple(e) for j in (1,2) for e in q[f'edges_part{j}']};assert q['n']==12 and len(E)==59
    P=mod.colours(12,E);assert len(P)==6
    z=json.loads((p/'scopes.json').read_text())
    F=[
        [(0,1),(1,2),(2,3),(3,4)],[(0,1),(0,2),(0,3),(0,4)],[(0,1),(0,2),(0,3),(3,4)],
        [(0,1),(1,2),(2,3),(0,3)],[(0,1),(0,2),(1,2),(2,3)],
        [(0,1),(1,2),(2,3),(4,5)],[(0,1),(0,2),(0,3),(4,5)],[(0,1),(0,2),(1,2),(3,4)],
        [(0,1),(1,2),(3,4),(4,5)],[(0,1),(1,2),(3,4),(5,6)],[(0,1),(2,3),(4,5),(6,7)]]
    U=set(itertools.combinations(range(9),2))
    def graph(T):
        X=nx.Graph();X.add_nodes_from(range(9));X.add_edges_from(T);return X
    old=[graph(T) for T in F];seen=set()
    exact=[set(itertools.combinations(range(7),2))|{(0,7),(7,8)}|{(u,8) for u in S}
           for S in ((0,1,2,3),(1,2,3,4))]
    with TemporaryDirectory() as d:
        f=Path(d)/'deck.cnf';g=Path(d)/'deck.drat'
        for ix,Q in enumerate(z):
            H={tuple(e) for e in Q['internal']};D=U-H;s=len(D)
            if s==4:
                i=next(i for i,t in enumerate(old) if nx.is_isomorphic(graph(D),t))
                assert (4,i) not in seen;seen.add((4,i))
                if i==1:
                    print('star: see exact contact-budget proof',flush=True);continue
            else:
                assert s==9
                i=next(i for i,t in enumerate(exact) if nx.is_isomorphic(graph(H),graph(t)))
                assert (9,i) not in seen;seen.add((9,i))
            if a.pick is not None and ix!=a.pick:continue
            M=Master(12,E,9,H,P)
            if s==9:M.small_surplus()
            assert not Q['witnesses'] and not Q['unknown']
            with Solver(name='g4',bootstrap_with=M.F,with_proof=True) as S:
                assert S.solve() is False
                R=S.get_proof()
            if not R or R[-1].strip()!='0':R.append('0')
            CNF(from_clauses=M.F).to_file(str(f));g.write_text('\n'.join(R)+'\n')
            r=subprocess.run([str(a.checker.resolve()),str(f),str(g)],capture_output=True,text=True,check=True)
            assert 's VERIFIED' in r.stdout
            print('verified',s,i,len(M.F),flush=True)
    assert len(seen)==13
if __name__=='__main__':main()
