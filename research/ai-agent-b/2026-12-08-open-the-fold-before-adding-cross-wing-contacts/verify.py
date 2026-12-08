"""Verify the literal sparse-wing open folds; optionally replay plain DRAT.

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

    from collections import Counter
    H=read('source-wing-103-526.json')
    H['edges_part1'],H['edges_part2']=H['pages']
    S=native(H);B=S[0]|S[1];assert(H['n'],len(B))==(103,526)
    es=lambda W:{tuple(sorted(f))for f in W}
    E=lambda L,M:es((M[u],M[v])for u,v in L)
    for m,removed,added,body,i,j in [(518,11,6,35,265,253),(516,13,5,27,261,255)]:
        Q=read(f'open-fold-102-{m}.json');P=native(Q);V=P[0]|P[1];n=Q['n']
        assert n==102 and len(V)==m and list(map(len,P))==[i,j]
        x,y=Q['identified'];M={int(k):v for k,v in Q['quotient_map'].items()}
        assert set(M)==set(range(103)) and set(M.values())==set(range(102))
        assert x!=y and M[x]==M[y] and tuple(sorted((x,y))) not in B
        J=E(B,M);forbidden=max(nx.find_cliques(nx.Graph(J)),key=len)
        assert len(forbidden)>=9
        deleted=es(Q['deleted']);new=es(Q['added']);rank=es(Q['rank_donor'])
        assert deleted<=J and not J&new and len(deleted)==removed and len(new)==added
        assert J-deleted|new==V
        assert max(map(len,nx.find_cliques(nx.Graph(V))))<=8
        want=H['second_donor' if x==11 else 'first_donor']
        assert E(want,M)==rank and rank<=V and len({u for f in rank for u in f})==body
        groups=[{M[u]for f in H[q]for u in f}for q in ('first_donor','second_donor','third_donor')]
        counts=Counter(u for L in groups for u in L)
        private={u:j for j,L in enumerate(groups)for u in L if counts[u]==1}
        pairs={tuple(sorted((private[u],private[v])))for u,v in new}
        assert pairs=={(0,2),(1,2)}
        non8(n,V,a.drat_trim)
        print(f'{n}/{m}: no literal K9; preserved {body}-vertex body; '
              f'{added} new real links on two private-wing seams; {i}+{j} edges; exact nine')

if __name__=='__main__':
    main()
