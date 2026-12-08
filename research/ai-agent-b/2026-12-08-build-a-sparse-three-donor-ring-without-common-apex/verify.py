"""Verify the literal three-donor ring; optionally replay plain DRAT.

Requires networkx and python-sat. Use --drat-trim /path/to/drat-trim to
independently verify the 8-colour UNSAT proof of each source donor.
"""
from argparse import ArgumentParser
from itertools import combinations
import json
from pathlib import Path
import subprocess
import tempfile
import networkx as nx
from pysat.formula import CNF
from pysat.solvers import Solver

D=Path(__file__).parent

def read(name):
    return json.loads((D/name).read_text())

def native(q):
    n=q['n'];P=[]
    for i in range(2):
        H=q[f'edges_part{i+1}']
        assert all(0<=u<v<n for u,v in H)
        E={tuple(e) for e in H};assert len(E)==len(H)
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(E)
        valid,R=nx.check_planarity(G);assert valid;R.check_structure()
        if 'rotations' in q:
            raw={u:ns for u,ns in enumerate(q['rotations'][i])}
            assert set(raw)==set(range(n))
            S=nx.PlanarEmbedding();S.set_data(raw);S.check_structure()
            assert {tuple(sorted((u,v))) for u,v in S.edges}==E
        P.append(E)
    assert not P[0]&P[1];E=P[0]|P[1]
    if 'edges' in q: assert len(q['edges'])==len(E) and E=={tuple(e) for e in q['edges']}
    w=q.get('nine',q.get('colouring9'));assert len(w)==n and set(w)==set(range(9))
    assert all(w[u]!=w[v] for u,v in E)
    return P

def non8(n,E,checker):
    # An ordinary vertex/colour encoding, with an optional symmetry
    # break on a deterministically chosen clique.
    F=CNF();v=lambda u,c:8*u+c+1
    for u in range(n):
        F.append([v(u,c) for c in range(8)])
        F.extend([-v(u,c),-v(u,d)] for c,d in combinations(range(8),2))
    F.extend([-v(u,c),-v(w,c)] for u,w in sorted(E) for c in range(8))
    K=max((tuple(sorted(X))for X in nx.find_cliques(nx.Graph(sorted(E)))),key=lambda X:(len(X),X))
    assert len(K)<=8
    F.extend([v(u,c)] for c,u in enumerate(K))
    with Solver(name='g4',bootstrap_with=F.clauses,with_proof=bool(checker)) as s:
        assert s.solve() is False
        proof=s.get_proof() if checker else None
    if checker:
        with tempfile.TemporaryDirectory()as tmp:
            a,b=Path(tmp)/'eight.cnf',Path(tmp)/'eight.drat'
            F.to_file(a)
            if not proof or proof[-1].strip()!='0':proof.append('0')
            b.write_text('\n'.join(proof)+'\n')
            r=subprocess.run([checker,str(a),str(b)],check=True,text=True,capture_output=True)
            assert 's VERIFIED' in r.stdout

def main():
    p=ArgumentParser();p.add_argument('--drat-trim',type=str);a=p.parse_args()

    rank={}
    for name in ('literal-sparse-nine-27-120.json','literal-sparse-nine-59-260.json'):
        d=read(name);n=d['n'];P=native(d);E=P[0]|P[1];non8(n,E,a.drat_trim);rank[name]=(P,n)
        print(f'donor {n}/{len(E)}: exact nine; native pages {len(P[0])}+{len(P[1])}')
    q=read('ring-138-640.json');p=read('two-donor-prefix-83-382.json')
    P=native(p);Q=native(q)
    assert p['n']==83 and len(P[0]|P[1])==382
    assert q['n']==138 and [len(W) for W in Q]==[322,318]
    def move(path,mapping):
        x,n=rank[path]
        mapping={int(k):v for k,v in mapping.items()}
        assert set(mapping)==set(range(n)) and len(set(mapping.values()))==n
        return set(mapping.values()),{tuple(sorted((mapping[u],mapping[v]))) for L in x for u,v in L}
    A,EA=move(p['sources'][0],{u:u for u in range(27)})
    B,EB=move(p['sources'][1],p['second_map'])
    C,EC=move(q['third_donor'],q['third_map'])
    assert A|B==set(range(83)) and A|B|C==set(range(138))
    assert A&B==set(p['overlap'])=={11,17,20}
    assert A&C=={15,18} and B&C=={38,44}
    assert not A&B&C and (A&C)|(B&C)==set(q['overlap'])
    assert EA|EB<=P[0]|P[1] and P[0]|P[1]|EC==Q[0]|Q[1]
    assert [sum(v==137 for _,v in nx.Graph(L).degree()) for L in Q]==[0,0]
    print('138/640: three intact exact-nine donors; pairwise shares 3,2,2; no common label; pages 322+318; exact nine')

if __name__=='__main__':
    main()
