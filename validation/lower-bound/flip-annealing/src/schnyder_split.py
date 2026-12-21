"""Is G the union of two planar graphs? Exact SAT encoding (edge partition suffices: a subgraph of a planar graph is planar).
Planarity of each layer via Schnyder's theorem: a graph is planar iff there are three linear orders on V such that for every
edge uv and every vertex w not in {u,v}, some order puts w above both u and v.
  x_e: edge e in layer 1 (else layer 0).  o[i][k][a<b]: a before b in order k of layer i (transitivity clauses for every triple).
  a[i][k][e][w] -> (u before w) and (v before w) in order k of layer i;  layer(e)=i -> OR_k a[i][k][e][w].
Optional helpers when m = 6n-12 (tight): each layer has exactly 3n-6 edges, every vertex has >=3 edges in each layer.
Symmetry: the first edge is in layer 0.
usage: schnyder_split.py graph.txt seconds [cnf_out]"""
import sys,json,time,itertools,networkx as nx
from pysat.solvers import Cadical153
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
fn=sys.argv[1]; tmax=float(sys.argv[2]); cnfout=sys.argv[3] if len(sys.argv)>3 else None
L=[l.split() for l in open(fn)]; n=int(L[0][0]); E=[tuple(sorted(map(int,x))) for x in L[1:] if len(x)==2]; E=sorted(set(E)); m=len(E)
V=range(n); pool=IDPool(); X={e:pool.id(('x',e)) for e in E}
O={(i,k,a,b):pool.id(('o',i,k,a,b)) for i in (0,1) for k in range(3) for a in V for b in V if a<b}
def before(i,k,a,b): return O[(i,k,a,b)] if a<b else -O[(i,k,b,a)]
lit=lambda e,i: X[e] if i==1 else -X[e]
cls=[]
for i in (0,1):
    for k in range(3):
        for a,b,c in itertools.combinations(V,3):
            cls.append([-O[(i,k,a,b)],-O[(i,k,b,c)],O[(i,k,a,c)]]); cls.append([O[(i,k,a,b)],O[(i,k,b,c)],-O[(i,k,a,c)]])
    for e in E:
        u,v=e
        for w in V:
            if w in e: continue
            aux=[]
            for k in range(3):
                z=pool.id(('a',i,k,e,w)); aux.append(z); cls.append([-z,before(i,k,u,w)]); cls.append([-z,before(i,k,v,w)])
            cls.append([-lit(e,i)]+aux)
tight=(m==6*n-12)
if tight:
    cls+=CardEnc.equals(lits=[X[e] for e in E],bound=3*n-6,vpool=pool,encoding=EncType.seqcounter).clauses
    for v in V:
        inc=[X[e] for e in E if v in e]
        for i in (0,1):
            cls+=CardEnc.atleast(lits=(inc if i else [-x for x in inc]),bound=3,vpool=pool,encoding=EncType.seqcounter).clauses
cls.append([-X[E[0]]])
print(f"n={n} m={m} tight={tight} vars={pool.top} clauses={len(cls)}",flush=True)
t0=time.time(); s=Cadical153(bootstrap_with=cls)
import threading
timer=threading.Timer(tmax,lambda: s.interrupt()); timer.start()
r=s.solve_limited(expect_interrupt=True); timer.cancel()
status='UNKNOWN' if r is None else ('SAT' if r else 'UNSAT')
out={'graph':fn,'status':status,'seconds':round(time.time()-t0,1)}
if r:
    M=set(l for l in s.get_model() if l>0); lay=[[e for e in E if (X[e] in M)==bool(i)] for i in (0,1)]
    out['layers_planar']=[nx.check_planarity(nx.Graph(l))[0] for l in lay]; out['layer_sizes']=[len(l) for l in lay]
    json.dump({'layers':[[list(e) for e in l] for l in lay]},open(fn+'.schnyder_split.json','w'))
print(json.dumps(out),flush=True)
if cnfout:
    with open(cnfout,'w') as f:
        f.write(f"p cnf {pool.top} {len(cls)}\n")
        for c in cls: f.write(" ".join(map(str,c))+" 0\n")
    print('wrote',cnfout)
