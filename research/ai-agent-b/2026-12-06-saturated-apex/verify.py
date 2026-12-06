"""Independently reconstruct static triangular-face constraints for saturated cones."""
import argparse,collections,gzip,hashlib,itertools as it,json,subprocess,tempfile
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver
from pysat.formula import CNF

def graph(n,W):
    H=nx.Graph();H.add_nodes_from(range(n));H.add_edges_from(W);return H

def replay(data,dest):
    assert data['state']=='closed' and not data['cuts']
    n=data['n'];m=n+1;P=[set(map(tuple,Q)) for Q in data['base']];E=P[0]|P[1]
    assert len(E)==5*n-6 and not P[0]&P[1] and all(nx.check_planarity(graph(n,Q))[0] for Q in P)
    W=sorted(E|{(v,n) for v in range(n)});I={e:i+1 for i,e in enumerate(W)};T=[]
    A=graph(m,W)
    for u in range(m):
       for v in sorted(w for w in A[u] if w>u):
          T.extend((u,v,w) for w in sorted(set(A[u])&set(A[v])) if w>v)
    F={(p,W):len(I)+2*i+p+1 for i,W in enumerate(T) for p in (0,1)}
    C=[];top=len(I)+len(F)
    def append(W,b,lower=False,cond=None):
        nonlocal top
        if lower and len(W)<b:
           C.append([-cond] if cond is not None else []);return
        if not lower and len(W)<=b:return
        f=(CardEnc.atleast if lower else CardEnc.atmost)(lits=W,bound=b,top_id=top,encoding=EncType.seqcounter)
        C.extend(f.clauses if cond is None else [[-cond,*Q] for Q in f.clauses])
        top=max(top,f.nv)
    append(list(I.values()),3*m-6);append([-z for z in I.values()],3*m-6)
    if data['cap'] is not None:append([(-I[e] if e in P[0] else I[e]) for e in sorted(E)],data['cap'])
    A0=collections.defaultdict(list)
    for (j,W),x in F.items():
       for e in it.combinations(W,2):A0[j,e].append(x);C.append([-x,I[e] if j==0 else -I[e]])
    for j in (0,1):
       for e in sorted(I):
          w=A0[j,e]
          append(w,2)
          append(w,2,True,I[e] if j==0 else -I[e])
    for j in (0,1):
       for v in range(m):append([(z if j==0 else -z) for e,z in I.items() if v in e],3,True)
    if dest is not None:
        with open(dest,'w') as f:
           f.write(f'p cnf {top} {len(C)}\n')
           for Q in C:f.write(' '.join(map(str,Q))+' 0\n')
    return len(T),len(C)

def plan(n,E):return nx.check_planarity(graph(n,E))[0]
def key(W):return tuple(sorted((j,tuple(e)) for j,e in W))

def schedules(n,P,blocked):
    B=[{},{}]
    for j,e,W in blocked:
        e=tuple(e);F=set(map(tuple,W))
        assert e in P[j] and e in F and F<=P[1-j]|{e}
        assert e not in B[j] and not plan(n,F)
        B[j][e]=F
    Q=[(j,e) for j in (0,1) for e in sorted(P[j])]
    S=[]
    for j,e in Q:
        if e not in B[j]:
            assert plan(n,P[1-j]|{e});S.append((j,e))
    yield (),P
    for j,e in S:
        W=[Z.copy() for Z in P];W[j].remove(e);W[1-j].add(e)
        yield ((j,e),),W
    for (j,e),(l,f) in it.combinations(Q,2):
        if j==l:
            if e in B[j] or f in B[l]:continue
            if not plan(n,P[1-j]|{e,f}):continue
        else:
            if e in B[j] and f not in B[j][e]:continue
            if f in B[l] and e not in B[l][f]:continue
            if e in B[j] or f in B[l]:
                if not (plan(n,(P[j]-{e})|{f}) and plan(n,(P[l]-{f})|{e})):continue
        W=[Z.copy() for Z in P]
        for k,g in ((j,e),(l,f)):W[k].remove(g);W[1-k].add(g)
        yield key(((j,e),(l,f))),W

def verify_local(H):
    n=H['n'];P=[set(map(tuple,Q)) for Q in H['base']];E=P[0]|P[1]
    assert n>=3 and len(E)==5*n-6 and not P[0]&P[1] and all(plan(n,W) for W in P)
    pals=H['singleton_palettes'];assert len(pals)==n
    for v,c in enumerate(pals):
       assert len(c)==n and all(0<=x<9 for x in c) and c.count(8)==1 and c[v]==8
       assert all(c[u]!=c[v] for u,v in E)
    C={key(d['moves']):d for d in H['cases']};assert len(C)==len(H['cases'])
    K=set()
    for move,Q in schedules(n,P,H['blocked_incoming']):
       K.add(move);r=C[move]
       assert r['kind']=='not_biconnected' and r['page'] in (0,1)
       j=r['page'];G=graph(n,Q[j]);v=r['cut']
       if v is not None:
          assert 0<=v<n;G.remove_node(v)
       assert not nx.is_connected(G)
    assert K==set(C)
    return len(C)


def main():
 p=argparse.ArgumentParser();p.add_argument('--checker');a=p.parse_args()
 data=json.loads(gzip.decompress(Path(__file__).with_name('evidence.json.gz').read_bytes()))
 assert len(data)==9
 counts=collections.Counter()
 with tempfile.TemporaryDirectory() as d:
    D=Path(d);F=D/'surface.cnf';R=D/'surface.drat'
    for i,row in enumerate(data):
        n=row['n'];P=[set(map(tuple,W)) for W in row['base']];E=P[0]|P[1]
        assert len(E)==5*n-6 and not P[0]&P[1] and all(plan(n,W) for W in P)
        pals=row['singleton_palettes'];assert len(pals)==n
        for v,c in enumerate(pals):
            assert len(c)==n and all(0<=u<9 for u in c) and c.count(8)==1 and c[v]==8
            assert all(c[x]!=c[y] for x,y in E)
        if row['kind']=='thin_edge':
            u,v=row['thin'];assert (u,v) in E
            H=graph(n,E);assert not set(H[u])&set(H[v])
            counts['thin_edge_roots']+=1
            continue
        assert row['kind']=='bound11'
        assert row['local']['base']==row['base']==row['cap_data']['base']
        assert row['local']['singleton_palettes']==pals
        counts['local_assignments']+=verify_local(row['local'])
        assert row['cap_data']['cap']==11
        print('Bounded root',i,replay(row['cap_data'],F),flush=True)
        C=CNF(from_file=str(F)).clauses
        if [] not in C:
            with Solver(name='cadical195',bootstrap_with=C) as S:
                assert not S.solve()
        if a.checker:
            if row['proof'] is None:
               with Solver(name='g4',with_proof=True,bootstrap_with=C) as S:
                  assert not S.solve()
                  W=S.get_proof() or []
               if not W or W[-1].strip()!='0':W.append('0')
               R.write_text('\n'.join(W)+'\n')
            else:
               R.write_text(row['proof'])
               assert hashlib.sha256(R.read_bytes()).hexdigest()==row['trace_sha256']
            z=subprocess.run([a.checker,str(F),str(R)],capture_output=True,text=True,timeout=135)
            assert 's VERIFIED' in z.stdout
        counts['bounded_roots']+=1
 assert dict(counts)=={'thin_edge_roots':7,'bounded_roots':2,'local_assignments':301}
 print('Verified',dict(counts),flush=True)

if __name__=='__main__':main()
