import json
import runpy
from pathlib import Path
import networkx as nx
from separator import edge as cut_edge, first as cut_failure, need as cut_need
from one_slot import obstruction, first as exact_cut

P=Path(__file__).resolve().parent
M=runpy.run_path(str(P.parent/'2026-12-07-rim-offset-donor-routing'/'check.py'))
edge,clique,donor,drawing=(M[k]for k in ('e','clique','donor','drawing'))

def main():
    for p in sorted(P.glob('control-*.json')):
        z=json.loads(p.read_text());q,E,R=drawing(z);C=q['colouring10']
        assert len(C)==q['n'] and set(C)==set(range(10)) and all(C[u]!=C[v]for u,v in E)
        F=clique(range(8));n=8
        for S in q['trace']:
            u,v=S['removed'];A,B=set(S['first']),set(S['second'])
            assert A and B and not A&B and A|B==set(range(n,n+7))
            F.remove(edge(u,v));F|=clique(range(n,n+7))|{edge(u,w)for w in A}|{edge(v,w)for w in B};n+=7
        assert F==set(map(tuple,q['frame_edges'])) and F<=E
        U=set();B=q['omitted_bags'];P0=[set(map(tuple,W))for W in q['fixed_pages']]
        assert len(q['regulators'])==2 and edge(*q['regulators'])in E
        for g,d,A in zip(q['regulators'],q['donors'],B,strict=True):
            K,S,F0=donor(d);U|=K|S
            assert F0<=E and set(A)=={w for w in K|S if edge(g,w)not in E}
            assert all(edge(g,w)in E or all(edge(w,v)in E for v in A)for w in range(n))
        A={int(u):v for u,v in z['literal_module_embedding'].items()}
        assert len(A)==len(set(A.values())) and len(A) in (15,17) and len(U)==13
        assert set(A)==U|set(q['regulators'])|(set(q['indirect_centres'])if len(A)==17 else set())
        assert not P0[0]&P0[1] and all(z['quotient_map'][v]==u for u,v in A.items())
        assert all(edge(A[u],A[v])in R[j]for j,W in enumerate(P0)for u,v in W)
        G=nx.Graph(sorted(E))
        if q['n']==58:
            S=(1,35,41,43,44);W={cut_edge(u,v) for u,v in G.subgraph(S).edges}
            assert not nx.is_connected(G.subgraph(set(G)-set(S)))
            assert W=={(1,43),(1,44),(43,44)}
            assert 6*q['n']-12-len(E)==1 and cut_need(S,W)[0]==3
            assert obstruction(G,S) is not None
        else:
            assert q['n']==65 and len(E) in (376,377)
            assert cut_failure(G) is None and exact_cut(G) is None
        print(p.name,q['n'],len(E),'physical',z['n'],list(map(len,R)),'module',list(map(len,P0)))

if __name__=='__main__':main()
