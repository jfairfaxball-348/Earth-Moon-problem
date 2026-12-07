"""Independent literal and chromatic check of the live three-anchor lifts."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx
from audit_asymmetric_apex import H11,e,color,planarity
def clique(A):return {e(u,v)for u,v in it.combinations(sorted(A),2)}
def check(x):
    q=x['target'];n=q['n'];E=set(map(tuple,q['edges']));h=q['apex'];g=q['guard'];C=q['centres'];S=set(map(tuple,q['stem']))
    W=set(map(tuple,q['initial']));V={u for f in W for u in f};assert W==clique(V)and len(V)==8
    for (a,b),T,Q in q['trace']:
        U=set(T);Q=set(Q);assert len(U)==7 and Q and Q<U and not U&V
        W.remove(e(a,b));W|=clique(U)|{e(a,u)for u in Q}|{e(b,u)for u in U-Q};V|=U
    assert W==set(map(tuple,q['frame'])) and W<=S<=E and e(h,g)in S and set(C)<=V
    assert ({e(h,u)for u in V}|{e(g,u)for u in V-set(C)})<=S
    n0=x['n'];H=[set(map(tuple,x[f'edges_part{j}']))for j in (1,2)];planarity(H,n0);G=set.union(*H);M=x['quotient_map']
    assert len(M)==n0 and set(M)==set(range(n)) and {e(M[u],M[v])for u,v in G}==E
    color(x['colouring9'],9,n0,G);color(q['colouring10'],10,n,E)
    for i,(D,P,c,f) in enumerate(zip(q['donors'],q['modules'],C,x['literal_module_embeddings'],strict=True)):
        A=set(map(tuple,D));U=H11(A,h);P=[set(map(tuple,W))for W in P];planarity(P,n);B=set.union(*P)
        assert A<=B<=E and all(e(u,c)in B or e(u,g)in B for u in U)
        f={int(u):v for u,v in f.items()}
        assert all(M[v]==u for u,v in f.items()) and len(f)==len(set(f.values()))
        assert all({e(f[u],f[v])for u,v in W}<=H[j]for j,W in enumerate(P))
        T={h,*q['anchors'][i]}
        if len(T)==3:
            for W in P:
                X=nx.Graph();X.add_nodes_from(set(q['module_labels'][i])-T);X.add_edges_from(d for d in W if not set(d)&T)
                assert not nx.has_path(X,g,c)
    return n,len(E),n0,list(map(len,H)),q['anchors']
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('graphs',type=Path,nargs='+');a=p.parse_args()
    for name in a.graphs:print(name.name,check(json.loads(name.read_text())))
