"""Verify the two literal caps and a destroyed whole six-colour port partition."""
import itertools,json,sys
from pathlib import Path
import networkx as nx
from proof import check_binary
def edge(u,v):return tuple(sorted((u,v)))
def main():
    z=json.loads(Path(__file__).with_name('case.json').read_text());n=z['n']
    def graph(q):return [{tuple(e) for e in q[f'edges_part{i}']} for i in (1,2)]
    A=graph(z['parent']);B=graph(z);F=B[0]|B[1]
    assert all(nx.check_planarity(nx.Graph(sorted(Q)))[0] for Q in (*A,*B)) and not A[0]&A[1] and not B[0]&B[1]
    assert len(F)==426 and all(len(W)==213 for W in B)
    assert min(dict(nx.Graph(sorted(F)).degree()).values())>=9
    for c,P in ((z['colouring9'],B),(z['baseline_colouring9'],A)):
        assert len(c)==n and all(c[u]!=c[v] for W in P for u,v in W)
    K=set()
    for P,Q in zip(z['port_sets'],z['bank_sets']):
        K|=set(itertools.combinations(sorted(Q),2))|{edge(u,v) for u in P for v in Q}
    for h in z['parent']['donors']:
        P,Q=h['ring'],h['bank']
        K|=set(itertools.combinations(sorted(Q),2))|{edge(u,v) for u in P for v in Q}|{edge(u,v) for u,v in zip(P,P[1:]+P[:1])}
    assert len(K)==248 and K<=F
    c=z['baseline_colouring9']
    for P,W in zip(z['port_sets'],z['target_patterns']):
        assert all((W[i]==W[j])==(c[u]==c[v]) for i,u in enumerate(P) for j,v in enumerate(P))
    # Fresh ordinary whole-graph formula, conditioning ONLY the first
    # cap. We do not need any claims about the second cap's marginal.
    X=lambda u,c:1+9*u+c
    C=[[X(u,c) for c in range(9)] for u in range(n)]
    C.extend([-X(u,a),-X(u,b)] for u in range(n) for a,b in itertools.combinations(range(9),2))
    C.extend([-X(u,c),-X(v,c)] for u,v in sorted(F) for c in range(9))
    P=z['port_sets'][0];W=z['target_patterns'][0]
    for i,j in itertools.combinations(range(len(P)),2):
        for c in range(9):
            a,b=X(P[i],c),X(P[j],c)
            if W[i]==W[j]:C.extend(([-a,b],[-b,a]))
            else:C.append([-a,-b])
    cert=check_binary(C,sys.argv[1]);print(n,len(F),"first-cap partition excluded",cert)
if __name__=='__main__':main()
