"""Independent exhaustive cap audit on the positive-weight support."""
import itertools,json
from pathlib import Path
import networkx as nx
def main():
    R=json.loads(Path(__file__).with_name('controls.json').read_text())
    for z in R:
        n=z['n'];P=[{tuple(e) for e in z[f'edges_part{j}']} for j in (1,2)];E=P[0]|P[1]
        assert not P[0]&P[1] and all(nx.check_planarity(nx.Graph(sorted(Q)))[0] for Q in P)
        W=z['vertex_weights'];cap=z['independent_weight_cap'];assert len(W)==n and all(isinstance(w,int) and 0<=w<=cap for w in W)
        A=[u for u,w in enumerate(W) if w];actual=0
        # Any set weighing over cap has a minimal overweight subset
        # with at most cap+1 positive integer weights.
        for k in range(1,cap+2):
            for U in itertools.combinations(A,k):
                if not any(e in E for e in itertools.combinations(U,2)):
                    q=sum(W[u] for u in U);assert q<=cap;actual=max(actual,q)
        c=z['colouring9'];assert all(c[u]!=c[v] for u,v in E)
        print('verified',n,len(E),sum(W),'/',actual,'support',len(A))
if __name__=='__main__':main()
