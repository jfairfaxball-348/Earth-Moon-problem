"""Verify the two-choice palette implications, the exact ten count, and the literal pages."""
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
arg=argparse.ArgumentParser();arg.add_argument('--drat',type=Path);a=arg.parse_args()
verified=set()
def choice_proof(n,E,ports):
    key=(n,frozenset(E),tuple(ports))
    if key in verified:return
    x,w,y=ports;assert edge(x,y)in E
    def v(u,c):return 1+9*u+c
    F=[]
    for u in range(n):
        F.append([v(u,c)for c in range(9)])
        F.extend([-v(u,c),-v(u,d)]for c,d in it.combinations(range(9),2))
    F.extend([-v(u,c),-v(t,c)]for u,t in sorted(E)for c in range(9))
    F.extend(([v(x,0)],[v(y,1)],[-v(w,0)],[-v(w,1)]))
    with Solver(name='cadical195',bootstrap_with=F,with_proof=bool(a.drat))as s:
        assert not s.solve()
        if a.drat:
            with tempfile.TemporaryDirectory()as d:
                f=Path(d)/'tile.cnf';q=Path(d)/'tile.drat'
                CNF(from_clauses=F).to_file(str(f));assert CDLL(None).fflush(None)==0
                s.solver.prfile.seek(0)
                with q.open('wb')as o:shutil.copyfileobj(s.solver.prfile,o)
                assert q.stat().st_size
                r=subprocess.run([str(a.drat.resolve()),str(f),str(q)],capture_output=True,text=True,check=True)
                assert 's VERIFIED' in r.stdout
    verified.add(key)
for f in sorted(p.glob('actual-odd-spare-ring-*.json')):
    z=json.loads(f.read_text());q=z['target'];N=q['n'];d=q['donor_n'];k=q['number_of_demands'];n=z['n'];D=edges(q['donor_edges'],d)
    assert k>=3 and k%2
    if d==7:
        assert D==set(it.combinations(range(7),2))
    else:
        assert d==9 and D=={e for e in it.combinations(range(9),2)if e[0]<4 or (e[1]-e[0])%5 in (1,4)}
    colour(q['donor_colouring7'],d,7,D)
    T=set(range(d));F=set(D);out=[]
    for t in q['tiles']:
        J={int(u):v for u,v in t['map'].items()}
        assert set(J)==set(range(len(J)))and len(set(J.values()))==len(J) and T.isdisjoint(J.values())
        T.update(J.values());A=[edges(W,len(J))for W in t['pages']]
        assert not A[0]&A[1]
        for W in A:rotation(len(J),W)
        E=A[0]|A[1];colour(t['colouring9'],len(J),9,E)
        x,w,y=q['tile_ports'];choice_proof(len(J),E,(x,w,y))
        S=set(t['split_contacts']);assert S<=set(range(d))
        F|={edge(J[u],J[v])for u,v in E}
        F|={edge(J[w],v)for v in set(range(d))-S}
        F|={edge(J[u],v)for u in (x,y)for v in S}
        out.append(J[w])
    assert len(out)==k and out==q['outputs'] and T==set(range(N))
    F|={edge(out[i-1],u)for i,u in enumerate(out)}
    assert F==edges(q['edges'],N)
    # On nine colours each pivot must agree with one of its two local
    # choices. The complementary contacts exclude all regulator hues
    # from that common hue. The odd output ring needs three, not two.
    colour(q['colouring10'],N,10,F)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(F)))))<=8
    P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    E=P[0]|P[1];M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))
    assert len(E)==len(F) and {edge(M[u],M[v])for u,v in E}==F
    colour(z['colouring9'],n,9,E)
    print('Verified',k,'two-choice tiles, regulator order',d,':',n,len(E),list(map(len,P)),'→',N,len(F),'exact ten')
print('Verified',len(verified),'distinct local two-choice implications.')
