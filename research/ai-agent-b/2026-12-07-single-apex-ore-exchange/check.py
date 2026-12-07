"""Independent NetworkX replay of cross-agent Ore construction roles."""
import argparse,itertools as it,json
from pathlib import Path
import networkx as nx

def e(u,v):
    assert u!=v
    return tuple(sorted((u,v)))

def clique(V):return set(it.combinations(sorted(V),2))

def drawing(z):
    n=z['n'];P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)];assert not P[0]&P[1]
    for A in P:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(sorted(A))
        assert set(G)==set(range(n))
        b,E=nx.check_planarity(G);assert b;E.check_structure()
    return P,set.union(*P)

def colour(C,k,n,E):
    assert len(C)==n and set(C)<=set(range(k)) and all(C[u]!=C[v]for u,v in E)

def ore8(t,X):
    W=set(range(t+8,t+15));S=set(X)
    assert S and S<W
    return clique(range(t,t+8))-{(t,t+1)}|clique(W)|{e(t,u)for u in S}|{e(t+1,u)for u in W-S}

def donor(z):
    P,E=drawing(z);assert z['n']==16 and z['terminals']==[0,1] and z['shared_vertex']==2
    S=set(z['first']);W=set(range(9,16))
    assert S and S<W
    assert E==clique(range(9))-{(0,1)}|clique({2}|W)|{e(0,u)for u in S}|{e(1,u)for u in W-S}
    colour(z['colouring9'],9,16,E)
    # The missing-edge endpoints coincide in eight, but the fresh
    # eight-clique (including vertex 2) excludes the coincident hue.
    return (16,len(E)),list(map(len,P))

def exchange(z):
    P,E0=drawing(z);colour(z['colouring9'],9,z['n'],E0);colour(z['colouring8'],8,z['n'],E0);q=z['target'];M=q['label_map']
    E={e(z['quotient_map'][u],z['quotient_map'][v])for u,v in E0}
    assert E==set(map(tuple,q['edges'])) and set(M)==set(z['quotient_map'])==set(range(q['n']))
    h,g=q['apex_pre'],q['regulator_pre'];assert (h,g)==(30,31)
    F=ore8(0,q['ore_halves'][0]);D=ore8(15,q['ore_halves'][1])
    B=set(q['donor_bag_pre']);R=set(q['indirect_frame_pre'])
    assert len(R)==2 and R<=set(range(15)) and set(range(15,30))>=B and B
    assert len(set(M[u]for u in range(15)))==len(set(M[u]for u in range(15,30)))==15
    roles=set(range(30));assert M[h]!=M[g] and not {M[h],M[g]}&{M[u]for u in roles}
    U=F|D|{e(h,u)for u in roles|{g}}|{e(g,u)for u in roles-(R|B)}|{e(u,v)for u,v in it.product(R,B)}
    assert E=={e(M[u],M[v])for u,v in U}
    colour(q['colouring10'],10,q['n'],E)
    # D needs eight and cannot use h's hue. Its occurrence of g's
    # hue lies in B. Hence every role in F avoids both h and g.
    return(q['n'],len(E)),(z['n'],list(map(len,P)))

def wedge(z):
    P,E=drawing(z);q=z['n'];assert q==22
    c=z['colouring9'];colour(c,9,q,E)
    old={e(u,v)for W in z['old_pages']for u,v in W};holes=set(map(tuple,z['old_holes']))
    assert E==old|holes and holes=={(15,19),(18,19)} and len(E)==115
    u,v=z['terminal'];assert (u,v)==(20,21) and c[u]!=c[v]
    X=set(range(13,20));D=set(range(11))
    assert clique(X)<=E and (u,v)not in E and {a for a in X if e(u,a)in E}==set(z['first'])
    assert {a for a in X if e(v,a)in E}==X-set(z['first'])
    DG=nx.Graph([f for f in E if set(f)<=D]);K={a for a,t in DG.degree if t==10};C=D-K
    assert len(K)==6 and len(C)==5 and all(DG.subgraph(C).degree(a)==2 for a in C) and nx.is_connected(DG.subgraph(C))
    assert clique(K)|{e(a,b)for a,b in it.product(K,C)}<=E
    assert (11,12)in E
    for g in (11,12):
        bag={a for a in D if e(g,a)not in E}
        assert all(e(g,x)in E or all(e(x,b)in E for b in bag)for x in X|{u,v})
    # Each terminal and each vertex of X excludes the two guard
    # hues. A common terminal hue would be forbidden across all X.
    return(q,len(E)),list(map(len,P))

def main():
    p=argparse.ArgumentParser();p.add_argument('kind',choices=('donor','exchange','wedge'));p.add_argument('files',type=Path,nargs='+');a=p.parse_args()
    for f in a.files:print(f.name,*globals()[a.kind](json.loads(f.read_text())))
if __name__=='__main__':main()
