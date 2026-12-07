"""Replay vertex peeling, colour lower certificates, and the actual two pages."""
import argparse
import itertools as it
import json
import runpy
import shutil
import subprocess
import tempfile
from ctypes import CDLL
from pathlib import Path
import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver
p=Path(__file__).resolve().parent
b=runpy.run_path(str(p.parent/'2026-12-07-shared-rectangle'/'check.py'))
edge,edges,rotation,colour=[b[k]for k in ('uv','edges','rotation','colour')]
a=argparse.ArgumentParser();a.add_argument('--drat',type=Path);p0=a.parse_args()
for f in sorted(p.glob('core-*.json')):
    z=json.loads(f.read_text());q=z['target'];n=z['n'];N=q['n'];src=z['original_target'];m=src['n']
    A=edges(src['edges'],m);G=nx.Graph(sorted(A));G.add_nodes_from(range(m))
    H=nx.k_core(G,9);Q=sorted(H);M={u:i for i,u in enumerate(Q)}
    assert len(Q)==N and set(range(m))-set(Q)==set(z['removed_target_labels'])
    D={edge(M[u],M[v])for u,v in H.edges};assert D==edges(q['edges'],N)
    colour(q['colouring10'],N,10,D)
    assert q['colouring10']==[src['colouring10'][v]for v in Q]
    old=z['older_map'];u=[i for i,x in enumerate(old)if x in Q];J={v:i for i,v in enumerate(u)}
    W=[edges(z[f'edges_part{j}'],n)for j in (1,2)];assert not W[0]&W[1]and len(u)==n
    for P,B in zip(W,z['older_pages'],strict=True):
        assert P=={edge(J[u],J[v])for u,v in B if u in J and v in J}
        rotation(n,P)
    F=W[0]|W[1];M0=z['quotient_map'];assert M0==[M[old[i]]for i in u]
    assert len(F)==len(D)and {edge(M0[u],M0[v])for u,v in F}==D
    colour(z['colouring9'],n,9,F)
    # A nine-colouring of the core would extend in reverse deletion order.
    # Also check the compact core directly with a completely rebuilt CNF.
    v=lambda u,c:9*u+c+1
    C=[[v(u,c)for c in range(9)]for u in range(N)]
    C.extend([-v(u,c),-v(u,d)]for u in range(N)for c,d in it.combinations(range(9),2))
    C.extend([-v(u,c),-v(w,c)]for u,w in sorted(D)for c in range(9))
    g=nx.Graph(sorted(D));Q=sorted(max(nx.find_cliques(g),key=len));C.extend([v(u,c)]for c,u in enumerate(Q))
    with Solver(name='cadical195',bootstrap_with=C,with_proof=bool(p0.drat))as s:
        assert not s.solve()
        if p0.drat:
            with tempfile.TemporaryDirectory()as d:
                a=Path(d)/'core.cnf';b0=Path(d)/'core.drat'
                CNF(from_clauses=C).to_file(str(a));assert CDLL(None).fflush(None)==0
                s.solver.prfile.seek(0)
                with b0.open('wb')as w:shutil.copyfileobj(s.solver.prfile,w)
                assert b0.stat().st_size
                r=subprocess.run([str(p0.drat.resolve()),str(a),str(b0)],capture_output=True,text=True,check=True)
                assert 's VERIFIED' in r.stdout
    alpha=max(map(len,nx.find_cliques(nx.complement(g))))
    print('Verified',m,'→',N,'target labels,',len(D),'edges, actual',n,list(map(len,W)),'and independence number',alpha)
