"""Reconstruct the ordinary CNF of a certified fixed-page hub scope."""
import argparse,collections,gzip,hashlib,itertools as it,json,subprocess,tempfile
from pathlib import Path

import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.solvers import Solver

def graph(n,E):
    G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);return G

def independent_menu(n,m,P,J):
    W=list(it.product(range(n),range(n,m)))+list(J)
    result=[]
    for e in sorted(W):
        for j in (0,1):
            if nx.check_planarity(graph(m,P[j]|{e}))[0]:result.append((j,e))
    return result

def reconstruct(h,verify=True):
    n=h['n'];k=h['new'];m=n+k;J=set(map(tuple,h['template']))
    assert 1<=k<=4 and J<=set(it.combinations(range(n,m),2))
    P=[set(map(tuple,W)) for W in h['base']];U=P[0]|P[1]
    assert not P[0]&P[1] and h['minimum_new_degree']==9
    assert all(0<=u<v<n for u,v in U)
    entries=[(j,tuple(e)) for j,e in h['optional']]
    if verify:
        assert all(nx.check_planarity(graph(m,W))[0] for W in P)
        assert entries==independent_menu(n,m,P,J)
    X={e:i+1 for i,e in enumerate(entries)};A=collections.defaultdict(list)
    for j,e in entries:A[e].append(X[j,e])
    assert len(X)==len(entries)
    hard=[]
    for e,D in sorted(A.items()):
        if len(D)>1:hard.extend([-x,-y] for x,y in it.combinations(D,2))
        if e in J:hard.append(D)
    if not J<=set(A):hard.append([])
    top=len(X)
    for v in range(n,m):
        ids=sorted(i for (j,e),i in X.items() if v in e)
        if len(ids)<9:hard.append([]);continue
        cs=CardEnc.atleast(lits=ids,bound=9,top_id=top,encoding=EncType.seqcounter)
        hard.extend(cs.clauses);top=max(top,cs.nv)
    for j in (0,1):
        ids=sorted(i for (q,_),i in X.items() if q==j)
        cap=3*m-6-len(P[j])
        if cap<len(ids):
            cs=CardEnc.atmost(lits=ids,bound=cap,top_id=top,encoding=EncType.seqcounter)
            hard.extend(cs.clauses);top=max(top,cs.nv)

    geometry=[]
    for z in h['geometry']:
        j=z['page']
        if 'optional_pair' in z:
            F=set(map(tuple,z['optional_pair']));assert len(F)==2 and not F&U
            G=P[j]|F
        elif 'optional_star' in z:
            F=set(map(tuple,z['optional_star']));assert len(F)==3 and not F&U
            G=P[j]|F
        else:
            G=set(map(tuple,z['literal_edges']));F=G-P[j];assert F
        if verify:assert not nx.check_planarity(graph(m,G))[0]
        geometry.append([-X[j,e] for e in sorted(F)])
    assignments=[C for C in it.product(range(9),repeat=k) if all(C[u-n]!=C[v-n] for u,v in J)]
    palettes=[]
    for c in h['colourings']:
        assert len(c)==n and all(0<=u<9 for u in c) and all(c[u]!=c[v] for u,v in U)
        Q=collections.defaultdict(list)
        for (j,(u,v)),l in X.items():
            if u<n:Q[v,c[u]].append(l)
        # Keep all palette clauses, including redundant ones. The proof
        # reconstructed here need not match the search's clause ordering.
        C=[sorted(l for v,c0 in zip(range(n,m),D) for l in Q[v,c0]) for D in assignments]
        palettes.append(C)
    return top,hard,geometry,palettes

def replay(h,formula=None):
    assert h['state']=='complete'
    top,B,G,C=reconstruct(h,True)
    clauses=B+G+list(it.chain.from_iterable(C))
    if formula:
        with open(formula,'w') as f:
            f.write(f'p cnf {top} {len(clauses)}\n')
            for a in clauses:f.write(' '.join(map(str,a))+' 0\n')
    with Solver(name='cadical195',bootstrap_with=clauses) as S:
        assert not S.solve()
    return len(G),len(C),len(clauses)


def main():
 parser=argparse.ArgumentParser();parser.add_argument('--checker');a=parser.parse_args()
 here=Path(__file__).resolve().parent; rows=[]
 for d in sorted(here.glob('certificate-*.json.gz')):
   rows.extend(json.loads(gzip.decompress(d.read_bytes())))
 summary=json.loads((here/'summary.json').read_text())
 assert len(rows)==summary['templates']
 roots={}
 with tempfile.TemporaryDirectory() as temp:
   D=Path(temp);P=D/'placement.cnf';Q=D/'placement.drat'
   for row in rows:
     k=row['root'];h=row['scope'];root=roots.setdefault(k,(h['n'],h['base'],set()))
     assert root[:2]==(h['n'],h['base'])
     index=(h['new'],len(h['template']));assert index not in root[2];root[2].add(index)
     stats=replay(h,P)
     if a.checker:
       if row['proof'] is not None:
         Q.write_text(row['proof'])
         assert hashlib.sha256(Q.read_bytes()).hexdigest()==row['proof_sha256']
       else:
         from pysat.formula import CNF
         with Solver(name='g4',bootstrap_with=CNF(from_file=str(P)).clauses,with_proof=True) as S:
             assert not S.solve()
             W=S.get_proof() or []
         if not W or W[-1].strip()!='0':W.append('0')
         Q.write_text('\n'.join(W)+'\n')
       V=subprocess.run([a.checker,str(P),str(Q)],capture_output=True,text=True,timeout=135)
       assert 's VERIFIED' in V.stdout
     print(k,index,stats,('external proof verified' if a.checker else ''),flush=True)
 assert set(roots)==set(summary['roots'])
 for k,(n,b,t) in roots.items():
   assert summary['roots'][k]==dict(order=n,edges_by_page=list(map(len,b)))
   assert t==set((k,j) for k in (1,2,3) for j in range(k*(k-1)//2+1))
 print('Verified',len(roots),'complete root scopes and',len(rows),'templates.')
if __name__=='__main__':main()
