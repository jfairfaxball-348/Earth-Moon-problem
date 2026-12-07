"""Verify the concrete inputs of the two-crossing separator proof."""
import json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
a=json.loads((p.parent/'2026-12-07-colour-safe-target-compaction'/'actual-compacted-28-26.json').read_text())
t=a['target'];n=t['n'];F={tuple(e)for e in t['edges']};G=nx.Graph(sorted(F));S={9,10,12,13}
assert set(G)==set(range(n))and all(u<v for u,v in F)
assert n==26 and len(F)==6*n-13
C=list(nx.connected_components(G.subgraph(set(G)-S)));assert sorted(map(len,C))==[6,16]
H=G.subgraph(S);assert nx.is_connected(H) and all(H.degree(x)==2 for x in S)
assert set(tuple(sorted(e))for e in H.edges())=={(9,10),(9,12),(10,13),(12,13)}
assert all(t['colouring10'][u]!=t['colouring10'][v]for u,v in F)
print('Verified the exact cut-cycle structure on the 26-label target.')

# The repaired versions have independent colour lower qualifications.
import argparse
import itertools as it
import runpy
import shutil
import subprocess
import tempfile
from ctypes import CDLL
from pysat.formula import CNF
from pysat.solvers import Solver
arg=argparse.ArgumentParser();arg.add_argument('--drat',type=Path);option=arg.parse_args()
b=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[b[k]for k in ('uv','edges','rotation','colour')]
part={v:i for i,W in enumerate(C)for v in W}
for file in ('thinned.json','bridged.json'):
    z=json.loads((p/file).read_text());q=z['target'];n=z['n'];N=q['n'];D=edges(q['edges'],N)
    assert N==26 and edges(z['original_edges'],N)==F
    rm=edges(z['deleted_exact_edges'],N);add=edges(z['new_cross_contacts'],N)
    assert rm<=F and not add&F and D==F-rm|add and {(8,9),(8,14)}==rm
    assert all(u in part and v in part and part[u]!=part[v]for u,v in add)
    if file.startswith('bridged'):
        assert len(add)==1 and nx.is_connected(nx.Graph(sorted(D)).subgraph(set(range(N))-S))
    colour(q['colouring10'],N,10,D)
    P=[edges(z[f'edges_part{j}'],n)for j in (1,2)];M=z['quotient_map'];A=P[0]|P[1]
    assert not P[0]&P[1]and len(A)==len(D)and len(M)==n and set(M)==set(range(N))
    for W in P:rotation(n,W)
    assert {edge(M[u],M[v])for u,v in A}==D
    colour(z['colouring9'],n,9,A)
    def var(u,c):return 9*u+c+1
    F0=[[var(u,c)for c in range(9)]for u in range(N)]
    F0.extend([-var(u,c),-var(u,v)]for u in range(N)for c,v in it.combinations(range(9),2))
    F0.extend([-var(u,c),-var(v,c)]for u,v in sorted(D)for c in range(9))
    clique=sorted(max(nx.find_cliques(nx.Graph(sorted(D))),key=len))
    F0.extend([var(u,c)]for c,u in enumerate(clique))
    with Solver(name='cadical195',bootstrap_with=F0,with_proof=bool(option.drat))as s:
        assert not s.solve()
        if option.drat:
            with tempfile.TemporaryDirectory() as d:
                a1=Path(d)/'t.cnf';p1=Path(d)/'t.drat'
                CNF(from_clauses=F0).to_file(str(a1));assert CDLL(None).fflush(None)==0
                s.solver.prfile.seek(0)
                with p1.open('wb')as w:shutil.copyfileobj(s.solver.prfile,w)
                assert p1.stat().st_size
                r=subprocess.run([str(option.drat.resolve()),str(a1),str(p1)],capture_output=True,text=True,check=True)
                assert 's VERIFIED' in r.stdout
    print('Verified independently:',file,'physical',n,list(map(len,P)),'→',N,len(D),'exact ten.')
