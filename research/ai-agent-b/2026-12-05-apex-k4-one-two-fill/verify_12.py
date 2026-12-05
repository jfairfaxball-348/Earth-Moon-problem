"""Replay the one-red/two-blue completion mode, using native or ordinary CNF."""
import argparse,gzip,itertools as it,json,sys,threading,time
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
HERE=Path(__file__).resolve().parent
for suffix in ('2026-12-05-apex-k4-two-fill','2026-12-05-apex-k4-three-fill'):
    sys.path.insert(0,str(HERE.parent/suffix))
from layer_solver import run
from necessary_faces import generate as ordinary
from native_faces import generate as native
from burnside_fill_counts import counts
from fill_tuple_orbits import orbits

def edge(u,v):return tuple(sorted((u,v)))
def graph(n,E):H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(E);return H

def controls(plain=False):
    J=json.loads((HERE/'positive_controls.json').read_text())
    for x in J:
       n=x['n'];A=set(map(tuple,x['red']));B=set(map(tuple,x['blue']));Z=tuple(tuple(map(tuple,L)) for L in x['fills']);E=A|B
       assert len(E)==6*n-15 and not A&B
       assert len(Z[0])==1 and len(Z[1])==2
       for P,L in zip((A,B),Z):
          assert P.isdisjoint(L) and len(P|set(L))==3*n-6
          assert nx.check_planarity(graph(n,P|set(L)))[0]
       for method in (('g4',) if plain else ('g4','mc')):
          if method=='g4':C,Q=ordinary(n,E,Z,star=True)
          else:C,Q=native(n,E,Z,star=True,variant='nativelight')
          with Solver(name=method,bootstrap_with=C) as S:
             assert S.solve(assumptions=[v if e in A else -v for e,v in Q.items()])
    print(f'VERIFIED {len(J)} planar controls in the selected encodings',flush=True)

def try_native(n,E,pin,seconds):
    C,q=native(n,E,pin,star=True,lex=True,variant='nativelight')
    with Solver(name='mc',bootstrap_with=C) as S:
       T=threading.Timer(seconds,S.interrupt);T.daemon=True;T.start()
       try:z=S.solve_limited(expect_interrupt=True)
       finally:T.cancel();S.clear_interrupt()
    return 'UNSAT' if z is False else 'UNKNOWN'

def main():
 p=argparse.ArgumentParser()
 p.add_argument('deck');p.add_argument('--from-case',type=int,default=0);p.add_argument('--limit',type=int)
 p.add_argument('--case-seconds',type=float,default=8);p.add_argument('--plain-cnf',action='store_true')
 a=p.parse_args();controls(a.plain_cnf)
 f=HERE.parent/'2026-12-05-apex-k4'/'frontier.json.gz'
 h=next(x for x in json.loads(gzip.decompress(f.read_bytes())) if x['id']=='prior-0');n=h['n'];E={tuple(e) for e in h['edges']}
 G=graph(n,E);q=counts(G);D=json.load(open(a.deck));assert D['n']==n and D['d']==3
 made=orbits(h,time.monotonic()+180)
 assert json.dumps(made['pairs'],sort_keys=True)==json.dumps(D['pairs'],sort_keys=True)
 P=D['pairs']['12'];assert len(P)==q['one_red_two_blue']==8725
 assert sum(x['weight'] for x in P)==10438725
 n0=a.from_case;n1=len(P) if a.limit is None else min(len(P),n0+a.limit)
 assert 0<=n0<=n1<=len(P)
 for i in range(n0,n1):
    pin=tuple(tuple(map(tuple,e)) for e in P[i]['fills']);assert list(map(len,pin))==[1,2]
    assert set(pin[0]).isdisjoint(E&set(pin[1]))
    z='UNKNOWN' if a.plain_cnf else try_native(n,E,pin,a.case_seconds)
    if z!='UNSAT':z,_,_,_=run(n,E,pin,a.case_seconds,'g4','seqcounter',star=True,lex=True)
    if z!='UNSAT':raise SystemExit(f'one-plus-two case {i}: {z}; not an exclusion')
    if (i-n0+1)%100==0:print(f'checked {i-n0+1} of {n1-n0}',flush=True)
 if n0==0 and n1==len(P):
    print('VERIFIED: all 8,725 one-red/two-blue fill cases infeasible')
 else:print(f'VERIFIED SCOPED CASES ONLY: {n1-n0} one-red/two-blue cases')
if __name__=='__main__':main()
