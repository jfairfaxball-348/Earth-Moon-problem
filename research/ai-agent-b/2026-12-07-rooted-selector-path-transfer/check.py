"""Replay all labelled obstructions used by the rooted path transfer."""
import base64
import gzip
import itertools
import json
from pathlib import Path
import networkx as nx
HERE=Path(__file__).resolve().parent

def e(a,b):
    assert a!=b
    return tuple(sorted((a,b)))

def maximum_clique(E):
    return max(nx.find_cliques(nx.Graph(sorted(E))),key=len)

def check(z):
    n=z["n"]
    E={e(*f) for f in z["edges"]}
    H=set(range(15));x=14;Y={2,7,13};W=set(range(15,n))
    G={f for f in E if set(f)<=H}
    R=G|{e(x,y) for y in Y}
    K=sorted(maximum_clique(R))
    assert len(K)>=9, (z["name"],K)
    proof=[]
    for y in sorted(Y):
        assert e(x,y) not in E
        A={f for f in E if set(f)<=W|{x,y}}
        M=lambda u:x if u==y else u
        B={e(M(u),M(v)) for u,v in A}
        if len(B)>6*(1+len(W))-12:
            proof.append(("density",len(W)+1,len(B)))
        else:
            C=sorted(maximum_clique(B))
            assert len(C)>=9,(z["name"],y,C)
            proof.append(("K9",C))
    print(z["name"],n,len(E),"completed centre",K,"arm minors",proof)

def saturated_seats(z):
    E0={e(*f) for f in z["edges"]}
    for q in json.loads((HERE/"saturated-seats.json").read_text()):
        o,p=q["overlap"];n=q["n"];M=q["old_target_map"];C=q["colouring10"]
        assert n==25 and M==[i if i<p else o if i==p else i-1 for i in range(26)]
        E={e(M[x],M[y]) for x,y in E0}
        assert len(E)==6*n-12 and len(C)==n and max(C)==9 and all(C[u]!=C[v] for u,v in E)
        S=set(q["separator"])
        assert S=={M[u] for u in [14,2,7,13,o]}
        G=nx.Graph(sorted(E));H=nx.Graph(G.subgraph(S))
        H.remove_edges_from(list(nx.bridges(H)))
        assert H.number_of_edges()==5
        V={M[i] for i in range(15)}-S;W={M[i] for i in range(15,26)}-S
        assert V and W and not V&W and V|W==set(G)-S
        assert not any(e(u,v) in E for u in V for v in W)
        print("25/138 overlapped",o,p,"separator cyclic edges",H.number_of_edges())

if __name__=="__main__":
    R=json.loads(gzip.decompress(base64.b64decode((HERE/"selector-inputs.json.gz.b64").read_bytes())))
    assert len(R)==8
    for z in R:check(z)
    saturated_seats(next(z for z in R if z["name"]=="shared-141"))
