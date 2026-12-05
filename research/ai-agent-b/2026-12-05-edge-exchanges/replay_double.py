"""Confirm two-edit exact-ten leads and scoped one-fill exclusions."""
import argparse,gzip,itertools as it,json,sys
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE.parent/'2026-12-05-one-fill'))
from face_model import checked
from verify import orbit_counts
def load(f):return json.loads(gzip.decompress(Path(f).read_bytes()))
def graph(n,E):
    H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(E)
    return H
def no_nine(n,E):
    C=max(nx.find_cliques(graph(n,E)),key=len)
    def x(u,j):return 9*u+j+1
    with Solver(name='g4') as S:
        for u in range(n):
            Z=[x(u,j) for j in range(9)]
            S.add_clause(Z)
            for a,b in it.combinations(Z,2):S.add_clause([-a,-b])
        for u,v in E:
            for j in range(9):S.add_clause([-x(u,j),-x(v,j)])
        for i,u in enumerate(sorted(C)[:9]):S.add_clause([x(u,i)])
        assert S.solve() is False

def main():
 p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('results');p.add_argument('--seconds',type=float,default=25);a=p.parse_args()
 H={h['lead']:h for h in load(a.source)};Z=load(a.results);checked_graphs=[]
 for h in Z['leads']:
    h0=H[h['source']];U={tuple(e) for e in h0['edges']}
    R={tuple(e) for e in h['removed']};A={tuple(e) for e in h['added']}
    assert len(R)==len(A)==2 and R<=U and not A&U
    n=h['n'];C=h['ten_certificate'];E={tuple(e) for e in h['edges']};V=h['original_labels']
    assert len(V)==n and len(set(V))==n and all(0<=v<h0['n'] for v in V)
    P={v:i for i,v in enumerate(V)}
    U=(U-R)|A
    assert E=={tuple(sorted((P[u],P[v]))) for u,v in U if u in P and v in P}
    assert len(C)==n and all(0<=c<10 for c in C) and all(C[u]!=C[v] for u,v in E)
    no_nine(n,E)
    G=graph(n,E);assert not any(nx.is_isomorphic(G,G0) for G0 in checked_graphs)
    checked_graphs.append(G)
    proof=h.get('one_fill_orbits')
    if proof is not None:
        P=[tuple(e) for e in proof['representatives']]
        K=orbit_counts(n,E,proof['generators'],P);assert K==proof['orbit_sizes']
        for e in P:
            s,_,_=checked(n,E,e,a.seconds)
            if s!='UNSAT':raise SystemExit(f'new lead {h["id"]}, fill {e}: {s}')
        print(f'VERIFIED {h["id"]}: exact ten; all {len(K)} fill orbits infeasible')
    else:print(f'VERIFIED {h["id"]}: exact ten; geometry not claimed')
 print(f'{len(checked_graphs)} pairwise nonisomorphic checked graphs')
if __name__=='__main__':main()
