"""Plain labelled replay: exact 4+3+3 palette proof and literal three-port charts."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx
from audit_asymmetric_apex import H11,color,e,planarity

def donor(W):
    G=nx.Graph(sorted(W));C={u for u,d in G.degree if d==10}
    assert len(C)==6
    return H11(W,min(C))
def relations(T,E,V):
    for a,b in it.combinations(sorted(T),2):
        if e(a,b) not in E:
            assert all(e(a,u)in E or e(b,u)in E for u in V)
def check(q):
    n=q['n']
    if 'donors' not in q:
        P=[set(map(tuple,q[f'edges_part{j}']))for j in (1,2)];planarity(P,n);E=set.union(*P)
        color(q['colouring9'],9,n,E);D=set(map(tuple,q['donor_edges']));V=donor(D)
        T=set(q['ports']);assert len(T)==3 and not T&V and D<=E
        relations(T,E,V)
        return 'literal exact-nine, three distinct port hues',n,len(E),list(map(len,P))
    E=set(map(tuple,q['edges']));D=[set(map(tuple,W))for W in q['donors']];V=[donor(W)for W in D]
    T=[set(W)for W in q['ports']];assert list(map(len,T))==[4,3,3];assert sum(map(len,T+V))==len(set.union(*T,*V))==n
    for A,B in it.combinations(T,2):assert {e(u,v)for u,v in it.product(A,B)}<=E
    assert {e(u,v)for u,v in it.combinations(sorted(T[2]),2)}<=E
    for W,U,A in zip(D,V,T[:2],strict=True):
        assert W<=E;relations(A,E,U)
    P=[set(map(tuple,W))for W in q['literal_seed']];planarity(P,n);assert set.union(*P)<=E and D[0]|D[1]<=set.union(*P)
    color(q['colouring10'],10,n,E)
    return 'exact ten, complete two-layer split unverified',n,len(E),list(map(len,P))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,*check(json.loads(f.read_text())))
