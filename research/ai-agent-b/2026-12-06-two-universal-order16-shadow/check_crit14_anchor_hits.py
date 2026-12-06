"""Independently census literal e46 outputs, with ordinary exact colour replay."""
from pathlib import Path
from itertools import combinations
from collections import Counter
import argparse,json
import networkx as nx
from pysat.solvers import Solver

def covers(n,E,k,deleted=None):
    R=set(E)
    if deleted:R.remove(deleted)
    C=[[k*v+i+1 for i in range(k)] for v in range(n)]
    C.extend([-k*u-i-1,-k*v-i-1] for u,v in sorted(R) for i in range(k))
    with Solver(name='g4',bootstrap_with=C) as S:
        return S.solve()

def parse(p):
    n=14;Z=[];M=[]
    for line in p.read_text().splitlines():
        X=list(map(int,line.split()));assert len(X)==14
        E=set(combinations(range(6),2))
        E|={(6+u,6+v) for u,v in combinations(range(8),2) if X[u]>>v&1}
        E|={(a,6+u) for a in range(6) for u in range(8) if X[8+a]>>u&1}
        assert len(E)==46
        G=nx.Graph(E); assert len(G)==14 and min(dict(G.degree()).values())>=6
        i=next((i for i,g in enumerate(M) if nx.is_isomorphic(g,G)),None)
        if i is not None:Z[i]['labelled']+=1;continue
        assert not covers(n,E,6) and covers(n,E,7) and all(covers(n,E,6,e) for e in E)
        C=[set(q) for q in nx.find_cliques(G) if len(q)>=6]
        a=nx.graph_clique_number(nx.complement(G)) if hasattr(nx,'graph_clique_number') else max(map(len,nx.find_cliques(nx.complement(G))))
        disj=[(sorted(A),sorted(B)) for A,B in combinations(C,2) if not A&B]
        Z.append(dict(n=n,edges=sorted(E),labelled=1,alpha=a,six_cliques=len(C),witness_disjoint=disj))
        M.append(G)
    return Z

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
 Z=parse(a.source);a.out.write_text(json.dumps(Z)+'\n')
 print([(x['labelled'],x['alpha'],x['six_cliques'],len(x['witness_disjoint'])) for x in Z])
