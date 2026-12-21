"""Decide whether a tight graph G (m = 6n-12) is the union of two edge-disjoint sphere triangulations.
Variables: x_e (edge e in layer 1 if true, else layer 0); f[T,i] (triangle T is a face of layer i).
Base clauses (all valid for any decomposition into two triangulations of the sphere, n >= 4):
  F1  f[T,i] -> every edge of T is in layer i
  F2  an edge of layer i lies in exactly two faces of layer i (at least two: |S| clauses; at most two: triples)
  F3  each layer has exactly 3n-6 edges (needed: m = 6n-12 and each planar layer has <= 3n-6)
  F4  every vertex has at least 3 incident edges in each layer
  S   symmetry: the first edge is in layer 0 (swap layers otherwise)
Lazy cuts (valid for triangulations):
  L   if the faces of layer i at v forming one closed cycle C are all chosen, no other edge at v is in layer i
  K   connectivity: for a layer-i component U, some edge between U and V-U is in layer i
Every model is checked with networkx planarity at the end."""
import sys,json,time,itertools,networkx as nx
from pysat.solvers import Cadical153
from pysat.card import CardEnc,EncType
from pysat.formula import IDPool
fn=sys.argv[1]; tmax=float(sys.argv[2]); cnfout=sys.argv[3] if len(sys.argv)>3 else None
L=[l.split() for l in open(fn)]; n=int(L[0][0]); E=[tuple(sorted(map(int,x))) for x in L[1:] if len(x)==2]; m=len(E)
assert m==6*n-12, (n,m)
G=nx.Graph(E); eid={e:i for i,e in enumerate(E)}; adj={v:set(G[v]) for v in G}
tris=sorted({tuple(sorted((a,b,c))) for a,b in E for c in adj[a]&adj[b]})
pool=IDPool(); X=lambda e: pool.id(('x',e)); Fv=lambda t,i: pool.id(('f',t,i))
for e in E: X(e)
for t in tris:
    for i in (0,1): Fv(t,i)
cls=[]; lit=lambda e,i: (X(e) if i==1 else -X(e))
by_edge={e:[] for e in E}
for t in tris:
    a,b,c=t
    for e in ((a,b),(a,c),(b,c)): by_edge[e].append(t)
for t in tris:
    a,b,c=t
    for i in (0,1):
        for e in ((a,b),(a,c),(b,c)): cls.append([-Fv(t,i),lit(e,i)])
for e in E:
    S=by_edge[e]
    for i in (0,1):
        fs=[Fv(t,i) for t in S]
        if len(fs)<2: cls.append([-lit(e,i)]); continue
        for j in range(len(fs)): cls.append([-lit(e,i)]+[f for k,f in enumerate(fs) if k!=j])
        for a,b,c in itertools.combinations(fs,3): cls.append([-a,-b,-c])
card=CardEnc.equals(lits=[X(e) for e in E],bound=3*n-6,vpool=pool,encoding=EncType.seqcounter); cls+=card.clauses
for v in G:
    inc=[X(tuple(sorted((v,u)))) for u in adj[v]]
    for i in (0,1):
        ls=inc if i==1 else [-x for x in inc]
        c=CardEnc.atleast(lits=ls,bound=3,vpool=pool,encoding=EncType.seqcounter); cls+=c.clauses
cls.append([-X(E[0])])
print(f"n={n} m={m} triangles={len(tris)} vars={pool.top} base clauses={len(cls)}",flush=True)
s=Cadical153(bootstrap_with=cls); cuts=[]; t0=time.time(); it=0; status='UNKNOWN'
while time.time()-t0<tmax:
    it+=1; r=s.solve()
    if not r: status='UNSAT'; break
    M=set(l for l in s.get_model() if l>0); lay={e:(1 if X(e) in M else 0) for e in E}
    faces={i:[t for t in tris if Fv(t,i) in M] for i in (0,1)}
    new=[]
    for i in (0,1):
        Li=nx.Graph([e for e in E if lay[e]==i]); Li.add_nodes_from(G)
        comps=list(nx.connected_components(Li))
        if len(comps)>1:
            for U in comps:
                cut=[lit(e,i) for e in E if (e[0] in U)!=(e[1] in U)]; new.append(cut)
        for v in G:
            fv=[t for t in faces[i] if v in t]
            # link graph of v: edges between the other two vertices of each face
            Lk=nx.Graph([tuple(x for x in t if x!=v) for t in fv])
            cc=list(nx.connected_components(Lk))
            if len(cc)>1:
                for C in cc:
                    Cf=[t for t in fv if all(x in C or x==v for x in t)]
                    others=[u for u in adj[v] if u not in C]
                    for u in others: new.append([-Fv(t,i) for t in Cf]+[-lit(tuple(sorted((v,u))),i)])
    if not new:
        ok=[nx.check_planarity(nx.Graph([e for e in E if lay[e]==i]))[0] for i in (0,1)]
        status='SPLIT' if all(ok) else 'MODEL_NOT_PLANAR'; break
    for c in new: s.add_clause(c); cuts.append(c)
    if it%50==0: print(f"  it={it} cuts={len(cuts)} t={time.time()-t0:.1f}",flush=True)
print(json.dumps({'graph':fn,'status':status,'iterations':it,'lazy_cuts':len(cuts),'seconds':round(time.time()-t0,1)}))
if status=='SPLIT':
    json.dump({'layers':[[list(e) for e in E if lay[e]==i] for i in (0,1)]},open(fn+'.split.json','w'))
if cnfout and status=='UNSAT':
    with open(cnfout,'w') as f:
        allc=cls+cuts; f.write(f"p cnf {pool.top} {len(allc)}\n")
        for c in allc: f.write(" ".join(map(str,c))+" 0\n")
    print('wrote',cnfout)
