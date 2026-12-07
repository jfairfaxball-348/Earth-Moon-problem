"""Check alternate physical splits and exact available reserve sockets."""
import base64
import gzip
import importlib.util
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
prev=HERE.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"
s=importlib.util.spec_from_file_location("source",prev/"check.py");S=importlib.util.module_from_spec(s);s.loader.exec_module(S)
old=S.old
e=old.edge
def sock(P,n,x,Y):
    out=[]
    for j,W in enumerate(P):
        for w in range(n):
            if w in set(Y)|{x}:continue
            G=old.nx.Graph(sorted(W|{e(w,n)}));G.add_nodes_from(range(n+1))
            if old.nx.check_planarity(G)[0]:out.append((j,w))
    return sorted(out)
def main():
    H,R,x,Y=S.host()
    src=S.load(prev/"host-source.json.gz.b64")
    n=src["target"]["n"];assert n==26
    Q=[{e(*f)for f in src[f"edges_part{j}"]}for j in(1,2)]
    assert len(sock(Q,n,x,Y))==4
    E=H|R
    for f in sorted(HERE.glob("centre-*.json.gz.b64")):
        z=S.load(f);F,counts=old.literal(z);P=[{e(*f)for f in z[f"edges_part{j}"]}for j in(1,2)]
        q=z["target"];M=z["quotient_map"];assert z["n"]==27 and M[:n]==list(range(n)) and M[n]==x
        assert {e(M[u],M[v])for u,v in F}==E=={e(*f)for f in q["edges"]} and len(F)==141
        Y={u for f0 in F if n in f0 for u in f0 if u!=n}
        D={f for f in F if n not in f};assert E==D|{e(x,y) for y in Y} and not D&{e(x,y) for y in Y}
        assert Y==set(z["selector_menu"])
        Q=sock(P,n,x,Y);assert Q==[tuple(a)for a in z["actual_reserve_sockets"]]
        double=[w for w in range(n)if (0,w)in Q and (1,w)in Q]
        print(len(D),sorted(Y),len(Q),"true cofacial sockets, both-page roles",double,"physical",counts)
if __name__=="__main__":main()
