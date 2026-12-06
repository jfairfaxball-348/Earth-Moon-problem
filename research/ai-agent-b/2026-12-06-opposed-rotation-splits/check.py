"""Check both true page splits and one parent palette that no longer extends."""
import gzip,json
from pathlib import Path
import networkx as nx
from splits import edge,adj,nine_core_size
def main():
    z=json.loads(gzip.decompress(Path(__file__).with_name('split.json.gz').read_bytes()))
    n=z['n'];v=z['split'];x=n-1
    P=[{tuple(e) for e in W} for W in z['parent_pages']]
    Q=[{tuple(e) for e in z[f'edges_part{i}']} for i in (1,2)]
    assert not(P[0]&P[1]) and not(Q[0]&Q[1])
    assert all(nx.check_planarity(nx.Graph(sorted(W)))[0] for W in (*P,*Q))
    N=[]
    for j,(E,F) in enumerate(zip(P,Q)):
        p=lambda a:v if a==x else a
        assert E=={edge(p(a),p(b)) for a,b in F if p(a)!=p(b)}
        assert ((v,x) in F)==(j==z['joining_page'])
        R=[{b if a==u else a for a,b in F if u in (a,b)}-{v,x} for u in (v,x)]
        assert R[0]&R[1]==set(z['role_bounds'][j])
        N.append(R)
    R=[N[0][i]|N[1][i] for i in (0,1)]
    assert [sorted(s) for s in R]==z['clone_neighbours']
    o=z['blocked_parent_colouring9']
    assert len(o)==n-1 and all(0<=c<9 for c in o)
    assert all(o[a]!=o[b] for E in P for a,b in E)
    for W in R:assert {o[u] for u in W}==set(range(9))-{o[v]}
    c=z['colouring9'];assert len(c)==n and all(0<=i<9 for i in c)
    assert all(c[a]!=c[b] for E in Q for a,b in E)
    E=Q[0]|Q[1];assert nine_core_size(adj(n,E))==z['score'][0]
    print('verified',n,len(E),len(Q[0]),len(Q[1]),'9-core',z['score'][0],'split degrees',*[len(W)+1 for W in R])
if __name__=='__main__':main()
