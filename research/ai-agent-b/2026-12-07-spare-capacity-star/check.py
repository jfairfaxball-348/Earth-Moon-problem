"""Verify the physical lighter star and optionally regenerate the checked triangulation refutation."""
import argparse
import gzip
import hashlib
import itertools as it
import runpy
import json
import subprocess
import tempfile
from ctypes import CDLL
from pathlib import Path
import shutil
from pysat.formula import IDPool
from pysat.solvers import Solver
import networkx as nx
from faces import generate
from domains import append_domains

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--drat-trim',help='Path to external drat-trim for the saturated geometry proof')
    a=p.parse_args()
    d=Path(__file__).resolve().parent
    z=json.loads((d/'lighter-star.json').read_text())
    P=[{tuple(e)for e in z[f'edges_part{j}']}for j in (1,2)]
    assert not P[0]&P[1]
    for W in P:
        G=nx.Graph();G.add_nodes_from(range(14));G.add_edges_from(W)
        ok,R=nx.check_planarity(G);assert ok;R.check_structure()
    E=P[0]|P[1];assert len(E)==66
    G=nx.Graph();G.add_nodes_from(range(11));G.add_edges_from(e for e in E if max(e)<11)
    U={v for v in G if G.degree(v)==10};C=G.subgraph(set(range(11))-U)
    assert len(U)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
    S={v for v in range(11)if (v,11)in E};assert len(S)==7
    for u in (12,13):assert {v for v in range(11)if (v,u)in E}==set(range(11))-S
    assert (12,13)in E
    c=z['colouring9'];assert len(c)==14 and all(0<=x<9 for x in c) and all(c[u]!=c[w]for u,w in E)
    print('Verified a literal lighter 14/66 star with two virtual differences.')
    f=d/'lighter-cycle.json'
    if f.exists():
        base=runpy.run_path(str(d.parent/'2026-12-07-shared-rectangle'/'check.py'))
        edge,edges,rotation,colour=[base[k]for k in ('uv','edges','rotation','colour')]
        v=json.loads(f.read_text());n=v['n'];t=v['target'];N=t['n'];T=edges(t['edges'],N)
        assert N==43 and len(T)==234 and t['source_star']==z
        F=set(it.combinations(range(10),2))-edges(t['omitted_edges'],10);saved=set(range(10))
        args=[t['source_star']['center'],*t['source_star']['leaves']]
        for (c,u,w),x in zip(t['stars'],t['maps'],strict=True):
            J={int(k):a for k,a in x['port_map'].items()};assert len(J)==14 and len(set(J.values()))==14
            assert saved&set(J.values())=={c,u,w}and J[args[0]]==c and {J[args[1]],J[args[2]]}=={u,w}
            F|={edge(J[u],J[v])for u,v in E};saved|=set(J.values())
        assert F==T and saved==set(range(N))
        # Each omitted host pair is impossible in nine colours because its
        # two labels collectively contact the full old nine-colour palette.
        colour(t['colouring10'],N,10,T)
        A=[edges(v[f'edges_part{j}'],n)for j in (1,2)]
        assert not A[0]&A[1]
        for W in A:rotation(n,W)
        B=A[0]|A[1];M=v['quotient_map'];assert {edge(M[u],M[w])for u,w in B}==T
        colour(v['colouring9'],n,9,B)
        print('Verified lighter physical six-cycle:',n,len(B),list(map(len,A)))
    if not a.drat_trim:return
    ref=d.parent/'2026-12-07-shared-edge-ownership'/'controls.json.gz'
    roots=json.loads(gzip.decompress(ref.read_bytes()))
    q,=[z['target']for z in roots if z['kind']=='two' and z['target']['n']==50]
    n=q['n'];E={tuple(e)for e in q['edges']};assert len(E)==288==6*n-12
    # In any split into planar layers, both layers must be triangulations.
    # Use only necessary face incidences and local cycle-domain constraints.
    F,J=generate(n,E,[(),()]);I=IDPool(start_from=F.nv+1);b=I.id();F.append([b])
    append_domains(n,E,E,E,[(),()],J,F,I,b,13)
    print('Necessary model:',F.nv,len(F.clauses),flush=True)
    with tempfile.TemporaryDirectory()as tmp:
        d0=Path(tmp);cnf=d0/'case.cnf';proof=d0/'case.drat';F.to_file(str(cnf))
        with Solver(name='cadical195',bootstrap_with=F.clauses,with_proof=True)as s:
            assert s.solve() is False
            assert CDLL(None).fflush(None)==0
            f=s.solver.prfile;f.seek(0)
            with proof.open('wb')as g:shutil.copyfileobj(f,g)
        out=subprocess.run([str(Path(a.drat_trim).resolve()),str(cnf),str(proof)],capture_output=True,text=True,check=True)
        assert 's VERIFIED' in out.stdout
        print('Externally verified geometric refutation:',hashlib.sha256(proof.read_bytes()).hexdigest())
if __name__=='__main__':main()
