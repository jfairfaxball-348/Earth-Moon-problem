#!/usr/bin/env python3
"""Reconstruct the support-space clauses and externally verify fresh DRAT."""
import argparse,gzip,itertools as it,json,subprocess,tempfile
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def formula(d):
 n=d['n'];m=n+2;E={tuple(e) for e in d['old_edges']};A,B=map(set,(d['left'],d['right']));linked=d['linked']
 assert n==21 and len(E)==99 and A|B==set(range(n)) and len(A&B)==2
 assert not any((u in A-B and v in B-A) or (u in B-A and v in A-B) for u,v in E)
 P=[set(map(tuple,T)) for T in d['old_pages']];assert len(P)==2 and not P[0]&P[1] and P[0]|P[1]==E
 G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
 assert all(nx.check_planarity(nx.Graph(Q))[0] for Q in P)
 assert all(0<=u<v<n for u,v in E)
 H={(u,j):1+2*u+j for u in range(n) for j in range(2)};top=2*n;C=[]
 def fresh():
    nonlocal top
    top+=1;return top
 def card(W,b,lo=False,flag=None):
    nonlocal top
    if lo and b>len(W) or not lo and b<0:C.append([] if flag is None else [-flag]);return
    if lo and b<=0 or not lo and b>=len(W):return
    V=(CardEnc.atleast if lo else CardEnc.atmost)(lits=W,bound=b,top_id=top,encoding=EncType.seqcounter)
    top=max(top,V.nv);C.extend(V.clauses if flag is None else [[-flag,*x] for x in V.clauses])
 for j in (0,1):
    W=[H[u,j] for u in range(n)];card(W,8 if linked else 9,True);card(W,n-1)
    if linked:
       f=fresh();card(W,9,True,f);C.extend([f,-H[u,j],H[u,1-j]] for u in range(n))
 card(list(H.values()),6*m-13-len(E)-int(linked))
 if linked:
    W=[]
    for u in range(n):
       f=fresh();a,b=H[u,0],H[u,1];W.append(f)
       C.extend([[-f,a,b],[-f,-a,-b]])
    C.append(W)
 else:C.extend([H[u,0],H[u,1]] for u in range(n))
 q=fresh();C.append([q])
 for u in range(n):
    a,b=H[u,0],H[u,1];p=fresh()
    C.extend([[-q,a,-b],[-p,q],[-p,a,-b],[-p,-a,b],[-q,-a,-b,p],[-q,a,b,p]])
    q=p
 for X in (A,B):
    h=sum(u in X and v in X for u,v in E)
    card([H[u,j] for u in X for j in (0,1)],6*len(X)-h-int(linked))
 cl={7:set(),8:set()}
 for K in nx.find_cliques(G):
    for l in cl:
       if len(K)>=l:cl[l].update(it.combinations(sorted(K),l))
 for k0,F in cl.items():
    for K in F:assert all(e in E for e in it.combinations(K,2))
 for K in sorted(cl[8]):
    for j in (0,1):C.append([-H[u,j] for u in K])
 if linked:
    for K in sorted(cl[7]):C.append([-H[u,j] for u in K for j in (0,1)])
 assert len(C)==d['base_clauses']
 single=set()
 for p in d['palettes']:
    assert len(p)==n and all(q in range(9) for q in p) and all(p[u]!=p[v] for u,v in E)
    if p.count(8)==1:single.add(p.index(8))
    W=[[H[u,j] for u in range(n) if p[u]==l] for j in (0,1) for l in range(9)]
    for a,b in it.product(range(9),repeat=2):
       if linked and a==b:continue
       C.append(W[a]+W[9+b])
 assert single==set(range(n))
 return top,C

def main():
 q=argparse.ArgumentParser(description=__doc__);q.add_argument('--drat-trim',required=True,type=Path)
 q.add_argument('--evidence',type=Path,default=Path(__file__).with_name('evidence.json.gz'));a=q.parse_args()
 rows=json.loads(gzip.decompress(a.evidence.read_bytes()))
 assert len(rows)==len({(d['root'],d['linked']) for d in rows}) and rows
 with tempfile.TemporaryDirectory() as p:
    F=Path(p)/'scope.cnf';W=Path(p)/'scope.drat'
    for d in rows:
       top,C=formula(d)
       with F.open('w') as f:
          f.write(f'p cnf {top} {len(C)}\n')
          for R in C:f.write(' '.join(map(str,R))+' 0\n')
       with Solver(name='g4',bootstrap_with=C,with_proof=True) as S:
          assert S.solve() is False
          q=S.get_proof()
       if not q or q[-1].strip()!='0':q.append('0')
       W.write_text('\n'.join(q)+'\n')
       a0=subprocess.run([str(a.drat_trim.resolve()),str(F),str(W)],capture_output=True,text=True,timeout=60)
       assert 's VERIFIED' in a0.stdout+a0.stderr,a0.stdout+a0.stderr
       print(d['root'],'linked' if d['linked'] else 'separate',len(d['palettes']),'s VERIFIED',flush=True)
if __name__=='__main__':main()
