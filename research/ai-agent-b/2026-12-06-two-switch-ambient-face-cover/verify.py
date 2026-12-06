#!/usr/bin/env python3
"""Reconstruct the two ordinary CNFs and externally check fresh DRAT traces."""
import argparse,gzip,hashlib,json,subprocess,tempfile
import collections,itertools as it
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def rebuild(x):
 d=x['root'];n=21;P=[set(map(tuple,L)) for L in d['old_pages']];E=P[0]|P[1];a=d['a'];X,Y=map(set,d['split'])
 assert a not in X|Y and not X&Y and X|Y|{a}==set(range(n)) and min(len(X),len(Y))>=2
 assert len(P)==2 and not (P[0]&P[1]) and len(E)==5*n-6
 def make(A):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(A);return G
 assert all(0<=u<v<n for u,v in E)
 assert all(nx.check_planarity(make(L))[0] for L in P)
 def cross(W,V,e):
    return (e[0] in W and e[1] in V) or (e[1] in W and e[0] in V)
 B={e for e in E if cross(X,Y,e)};assert B==set(map(tuple,d['cross']))
 p=min(set.intersection(*(set(e) for e in B)))
 Q=make(E);Q.remove_nodes_from((p,a));assert not nx.is_connected(Q)
 assert min(len(X-{p}),len(Y-{p}))>=1
 U=sorted(E|{tuple(sorted((u,v))) for u in X for v in Y});I={e:i+1 for i,e in enumerate(U)}
 top=len(U);C=[]
 def card(J,k,lo=False):
    nonlocal top
    if lo and k>len(J):C.append([]);return
    if not lo and k>=len(J):return
    F=(CardEnc.atleast if lo else CardEnc.atmost)(lits=J,bound=k,top_id=top,encoding=EncType.seqcounter)
    top=max(top,F.nv);C.extend(F.clauses)
 card(list(I.values()),len(E));card(list(I.values()),len(E),True)
 J=[-I[e] for e in sorted(E)];card(J,2);card(J,2,True)
 for v in range(n):card([i for e,i in I.items() if v in e],5,True)
 # All apex edges are present, while old edges may be switched in or out.
 nall=n+1;members=set(U)|{(i,n) for i in range(n)};slots=collections.defaultdict(list)
 for trio in it.combinations(range(nall),3):
    J=tuple(it.combinations(trio,2))
    if not all(e in members for e in J):continue
    top+=1;z=top
    for e in J:
       slots[e].append(z)
       if e in I:C.append([-z,I[e]])
 for e in sorted(members):
    L=slots[e];at=len(C);card(L,2,True)
    if e in I:
       for k in range(at,len(C)):C[k]=[-I[e],*C[k]]
    card(L,2)
 assert x['triangle_cover']
 assert len(C)==x['base_clauses']
 for W,V in x['vertex_cuts']:
    W,V=set(W),set(V)
    assert W and V and not W&V and n-3<=len(W|V)<=n and (W|V)<=set(range(n))
    C.append([i for e,i in I.items() if cross(W,V,e)])
 for c in x['palettes']:
    assert len(c)==n and all(0<=a<8 for a in c)
    C.append([i for (u,v),i in I.items() if c[u]==c[v]])
 assert x['state']=='closed' and not any(x[k] for k in ('forced_geometry','other_geometry','unknowns'))
 return top,C

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--drat-trim',type=Path,required=True)
 p.add_argument('--evidence',type=Path,default=Path(__file__).with_name('evidence.json.gz'));a=p.parse_args()
 data=json.loads(gzip.decompress(a.evidence.read_bytes()))
 assert [s['root']['name'] for s in data]==['root-01']
 with tempfile.TemporaryDirectory() as b:
    for x in data:
       top,C=rebuild(x);F=Path(b)/'scope.cnf';W=Path(b)/'scope.drat'
       with F.open('w') as f:
          f.write(f'p cnf {top} {len(C)}\n')
          for r in C:f.write(' '.join(map(str,r))+' 0\n')
       with Solver(name='g4',bootstrap_with=C,with_proof=True) as S:
          assert not S.solve();p=S.get_proof()
       if not p or p[-1].strip()!='0':p.append('0')
       W.write_text('\n'.join(p)+'\n')
       z=subprocess.run([str(a.drat_trim.resolve()),str(F),str(W)],capture_output=True,text=True,timeout=95)
       assert 's VERIFIED' in z.stdout+z.stderr,z.stdout+z.stderr
       print(x['root']['name'],len(x['palettes']),len(x['vertex_cuts']),hashlib.sha256(F.read_bytes()).hexdigest(),'s VERIFIED')
if __name__=='__main__':main()
