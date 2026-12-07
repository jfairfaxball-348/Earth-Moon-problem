"""Replay two actual reserves and their common planar markers."""
import gzip,base64,json
from pathlib import Path
import networkx as nx
HERE=Path(__file__).resolve().parent
def e(u,v): return tuple(sorted((u,v)))
def pages(q):return [{e(*f)for f in q[f'edges_part{i}']}for i in (1,2)]
def plan(n,P):
    G=nx.Graph(sorted(P));G.add_nodes_from(range(n))
    return nx.check_planarity(G)[0]
for f in sorted(HERE.glob("host-*.json.gz.b64")):
    z=json.loads(gzip.decompress(base64.b64decode(f.read_bytes())));n=z["n"];a,b=z["reserves"];x=z["probe"];Y=set(z["selectors"])
    P=pages(z);F=set.union(*P);Q=pages(z["host"]);u=z["host"]["quotient_map"]
    assert n==28 and (a,b,x)==(26,27,19)and all(plan(n,W)for W in P)and not P[0]&P[1]
    assert len(z["colouring9"])==n and all(0<=k<9 for k in z["colouring9"])
    assert all(z["colouring9"][s]!=z["colouring9"][t]for s,t in F)
    assert {v for f in F if a in f for v in f if v!=a}==Y=={v for f in F if b in f for v in f if v!=b}
    assert all(V<=W for V,W in zip(Q,P))and F==set.union(*Q)|{e(b,y)for y in Y}
    assert {e(u[s],u[t])for s,t in set.union(*Q)}=={e(*f0)for f0 in z['complete_image']['edges']}
    for j,w in z["joint_markers"]:
        assert 0<=w<26 and w not in Y|{x}
        assert plan(n,P[j]|{e(w,a),e(w,b)})
    print(n,len(F),sorted(Y),list(map(len,P)),len(z["joint_markers"]),"simultaneously cofacial marker pairs")
