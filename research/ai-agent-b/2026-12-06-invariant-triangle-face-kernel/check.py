"""Independently replay facial-triangle upper bounds with external DRAT."""
import argparse,collections,gzip,itertools,json,subprocess,tempfile
from pathlib import Path
import networkx as nx
from pysat.card import CardEnc,EncType
from pysat.formula import CNF
from pysat.solvers import Solver

def edges_of(q):return set(itertools.combinations(sorted(q),2))
def main():
    p=argparse.ArgumentParser();p.add_argument('atlas');p.add_argument('receipt_dir');p.add_argument('checker')
    p.add_argument('--ids',type=int,nargs='+',default=[0]);a=p.parse_args();checker_path=a.checker
    z=json.loads(gzip.decompress(Path(a.atlas).read_bytes()));R={r['id']:r for r in z['rotations']}
    n=z['root']['n'];P=[{tuple(e) for e in z['root'][f'edges_part{j}']} for j in (1,2)]
    assert len(P[0]|P[1])==193 and not P[0]&P[1] and n==38
    for ident in a.ids:
        r=R[ident];Q=[X.copy() for X in P];bound=0
        for j,e0 in r['moves']:
            e=tuple(e0);Q[j].remove(e);Q[1-j].add(e)
        for j,E in enumerate(Q):
            Z=json.loads((Path(a.receipt_dir)/f'host-{ident:03}-page-{j}'/'status.json').read_text())
            assert Z['state']=='native-bound'
            T=[tuple(q) for q in Z['eligible']];H={tuple(x['triangle']):x['attached_components'] for x in Z['nonfacial_triangles']}
            triangles={A for A in itertools.combinations(range(n),3) if edges_of(A)<=E}
            assert set(T)|H.keys()==triangles and not set(T)&H.keys() and len(T)==len(set(T))
            G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E);assert nx.is_connected(G)
            for tri,C in H.items():
                assert len(C)==2 and not set(tri)&set(C[0]+C[1]) and not set(C[0])&set(C[1])
                for V in C:
                    assert V and nx.is_connected(G.subgraph(V))
                    assert all(set(G[u])&set(V) for u in tri)
                assert not any(G.has_edge(u,v) for u,v in itertools.product(*C))
                outer=set(range(n))-set(tri)
                assert not nx.has_path(G.subgraph(outer),C[0][0],C[1][0])
            B=collections.defaultdict(list);m=len(T);F=CNF()
            for k,(u,v,w) in enumerate(T,1):
                B[u,v].append((k,1));B[v,w].append((k,1));B[u,w].append((k,0))
            for L in B.values():
                for X in itertools.combinations(L,3):F.append([-z for z,d in X])
                for (aa,x),(bb,y) in itertools.combinations(L,2):
                    s=aa+m if x else -(aa+m);t=bb+m if y else -(bb+m)
                    F.extend([[-aa,-bb,s,t],[-aa,-bb,-s,-t]])
            for c in Z['link_cycles']:
                A=[T[-i-1] for i in c];assert all(-m<=i<0 for i in c) and len(set(c))==len(c)
                def short(u):
                    L=nx.Graph();L.add_edges_from([sorted(set(q)-{u}) for q in A])
                    return len(L)<G.degree(u) and all(d==2 for v,d in L.degree) and nx.is_connected(L)
                assert any(short(u) for u in set.intersection(*(set(q) for q in A)))
                F.append(c)
            cap=Z['scope_upper'];assert cap<=m
            if cap<m:
                F.extend(CardEnc.atleast(list(range(1,m+1)),bound=cap+1,top_id=2*m,encoding=EncType.seqcounter).clauses)
                with Solver(name='g4',bootstrap_with=F.clauses,with_proof=True) as s:
                    assert s.solve() is False
                    proof=s.get_proof() or []
                    if not proof or proof[-1].strip()!='0':proof.append('0')
                with tempfile.TemporaryDirectory() as x:
                    f=Path(x)/'limit.cnf';g=Path(x)/'proof.drat';F.to_file(str(f));g.write_text('\n'.join(proof)+'\n')
                    rr=subprocess.run([checker_path,str(f),str(g)],capture_output=True,text=True,check=True)
                    assert 's VERIFIED' in rr.stdout
            h=len(E)-n+2-cap;bound+=h
            print(ident,j,'max triangular',cap,'min others',h,'oriented triangle vars',m,flush=True)
        print(ident,'embedding-invariant old nontriangular face floor',bound,flush=True)
if __name__=='__main__':main()
