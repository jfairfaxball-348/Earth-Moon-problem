"""Replay the actual triangle and its virtual fourth hue."""
import argparse,json
from pathlib import Path
import networkx as nx
from audit_asymmetric_apex import H11,color,planarity,e
def verify(z):
    n=z['n'];P=[set(map(tuple,z[f'edges_part{j}']))for j in (1,2)];E=set.union(*P)
    planarity(P,n);color(z['colouring9'],9,n,E)
    D=set(map(tuple,z['donor_edges']));G=nx.Graph(sorted(D));C={u for u,d in G.degree if d==10}
    V=H11(D,min(C));a=z['special'];B=z['tri_ports'];assert len(B)==3 and len(V|{a,*B})==n
    assert D<=E and {e(B[0],B[1]),e(B[1],B[2]),e(B[2],B[0])}<=E
    for b in B:
        assert e(a,b) not in E and all(e(a,u)in E or e(b,u)in E for u in V)
    return n,len(E),list(map(len,P))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('graphs',type=Path,nargs='+');a=p.parse_args()
    for f in a.graphs:print(f.name,verify(json.loads(f.read_text())))
