"""Bounded, resumable fixed-fill SAT/planarity sweep with checked link cuts."""
import argparse,collections,itertools as it,json,random,threading,time
from pathlib import Path
import networkx as nx
from pysat.solvers import Solver
from pysat.card import EncType
from fast_fixed_faces import generate
from fast_cached_faces import generate as generate_cached
from fast_special_faces import generate as generate_special
def edge(u,v):return (u,v) if u<v else (v,u)
def graph(V,E):H=nx.Graph();H.add_nodes_from(V);H.add_edges_from(E);return H

def run(n,E,pin,budget,engine,enc,proof=None,star=False,lex=False,cached=False,variant=None):
 begin=time.monotonic()
 if variant:C,q,D=generate_special(n,E,pin,getattr(EncType,enc),details=True,star=star,lex=lex,variant=variant)
 else:C,q,D=(generate_cached if cached else generate)(n,E,pin,getattr(EncType,enc),details=True,star=star,lex=lex)
 cuts=[]
 deadline=time.monotonic()+budget;V=set(range(n));rounds=0
 with Solver(name=engine,bootstrap_with=C,with_proof=bool(proof)) as S:
    while time.monotonic()<deadline:
       T=threading.Timer(max(.07,deadline-time.monotonic()),S.interrupt);T.daemon=True;T.start()
       try:r=S.solve_limited(expect_interrupt=True)
       finally:T.cancel();S.clear_interrupt()
       if r is None:break
       if r is False:
          if proof:
             proof.mkdir(exist_ok=True);C.to_file(str(proof/'proof.cnf'))
             P=S.get_proof() or []
             if not P or P[-1].strip()!='0':P.append('0')
             (proof/'proof.drat').write_text('\n'.join(P)+'\n')
             (proof/'cuts.json').write_text(json.dumps(cuts))
          return 'UNSAT',None,rounds,time.monotonic()-begin
       w=set(S.get_model());R={e for e,x in q.items() if x in w};new=[]
       if all(nx.check_planarity(graph(V,U))[0] for U in (R,E-R)):
          return 'PLANAR',(R,E-R),rounds,time.monotonic()-begin
       rounds+=1
       for k,(L,F,N) in enumerate(D):
          A={e for e,x in L.items() if x in w};H=graph(V,A)
          for W in nx.connected_components(H):
             if len(W)==n:break
             Z=[x for e,x in L.items() if (e[0] in W)!=(e[1] in W)]
             new.append((Z,{'kind':'connected','page':k,'vertices':sorted(W),'clause':Z}))
          A0=collections.defaultdict(list)
          for X,t in F.items():
             if t not in w:continue
             for u in X:A0[u].append((t,tuple(v for v in X if v!=u)))
          for u in V:
             seq=A0[u];J=nx.Graph(e for t,e in seq)
             if len(J)<3:continue
             for W in nx.connected_components(J):
                 if len(W)==len(J):break
                 assert len(W)>=3 and all(J.degree(v)==2 for v in W)
                 T=[t for t,e in seq if set(e)<=W];assert len(T)==len(W)
                 A1=set(J)-W
                 for v in sorted(A1)[:1]:
                    z=[-t for t in T]+[-L[edge(u,v)]]
                    new.append((z,{'kind':'closed_link','page':k,'v':u,'link':sorted(W),'extra':v,'clause':z}))
       if not new:
          for k,(L,F,N) in enumerate(D):
             A={e for e,x in L.items() if x in w};ok,H=nx.check_planarity(graph(V,A),counterexample=True)
             if ok:continue
             Q=[edge(*e) for e in H.edges()];assert not nx.check_planarity(graph(V,Q))[0]
             z=[-L[e] for e in Q];new.append((z,{'kind':'nonplanar','page':k,'edges':Q,'clause':z}))
       assert new
       for z,p in new:
          assert not any(x in w for x in z)
          S.add_clause(z);C.append(z);cuts.append(p)
 return 'UNKNOWN',None,rounds,time.monotonic()-begin
