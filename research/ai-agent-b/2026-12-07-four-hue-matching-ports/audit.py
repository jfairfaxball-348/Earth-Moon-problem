"""Independent structural replay of a literal four-hue matching and its closed six-core join."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx
from audit_asymmetric_apex import H11,color,e,planarity

def replay(z):
    n=z['n'];assert n==21
    P=[{e(*f) for f in W} for W in z['literal_seed']]
    planarity(P,15);U=set.union(*P)
    D={e(*f) for f in z['donor_edges']}
    V=H11(D,z['hinge']);assert V==set(range(11)) and D<=U
    c=z['colouring10'];T=z['guards']+z['centres'];Q=set(z['second_clique'])
    assert len(Q)==6 and set(Q)|set(T)|V==set(range(n))
    color(c[:15],10,15,U);assert len(set(c[:15]))<=9
    assert {e(*z['guards']),e(*z['centres'])}=={f for f in U if set(f)<=set(T)}
    for a,b in it.product(z['guards'],z['centres']):
        assert all(e(a,x) in U or e(b,x) in U for x in V)
    E={e(*f)for f in z['edges']}
    assert E==U|{e(a,b)for a,b in it.combinations(sorted(Q),2)}|{e(a,b)for a,b in it.product(T,Q)}
    color(c,10,n,E)
    G=nx.Graph(sorted(E));assert not nx.is_connected(G.subgraph(V|Q))
    assert len(E)==6*n-13 and len(U)==74 and not nx.cycle_basis(G.subgraph(T))
    return n,len(E),[len(W)for W in P],T

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,replay(json.loads(f.read_text())))
