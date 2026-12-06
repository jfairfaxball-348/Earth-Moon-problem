"""Check a local eight-port cap and a concrete weighted transversal separately."""
import itertools,json
from pathlib import Path
import networkx as nx
p=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def shifts(A):return {A[i:]+A[:i] for i in range(len(A))}
def main():
    a=json.loads((p/'template.json').read_text());W=set(a['ports']);B=set(a['bank'])
    E=[{tuple(x) for x in P} for P in a['pages']]
    assert len(W)==8 and len(B)==3 and not W&B and not E[0]&E[1]
    assert E[0]|E[1]=={e(u,v) for u in W for v in B}|set(itertools.combinations(sorted(B),2))
    for P,C0 in zip(E,a['cyclic']):
        C=tuple(C0);n=a['n'];assert set(C)==W
        # The cycle and the hub are virtual. The cyclic fan traces a
        # disk boundary giving simultaneous access to every port.
        G=nx.Graph(sorted(P|{e(u,v) for u,v in zip(C,C[1:]+C[:1])}|{e(n,u) for u in C}))
        good,R=nx.check_planarity(G);assert good
        X=tuple(R.neighbors_cw_order(n))
        assert X in shifts(C)|shifts(C[::-1])
    t=json.loads((p/'host-target.json').read_text())
    U=json.loads((p.parent/'2026-12-06-weighted-pocket-synthesis'/'controls.json').read_text())
    h=next(q for q in U if q['n']==t['n']);V=h['vertex_weights'];cap=t['cap']
    E0={tuple(x) for j in (1,2) for x in h[f'edges_part{j}']};L={u for u,w in enumerate(V) if w}
    S=set(t['ports']);assert sum(V)==t['mass'] and S<=L and len(S)==8
    K=0
    for i in range(1,cap+2):
        for Q in itertools.combinations(sorted(L),i):
            if any(e in E0 for e in itertools.combinations(Q,2)):continue
            w=sum(V[u] for u in Q);assert w<=cap
            if w==cap:assert set(Q)&S;K+=1
    assert K==t['tight_sets']==86
    print('verified eight-port cap and eight labels hitting all',K,'tight independent sets')
if __name__=='__main__':main()
