"""Replay geometric two-hinge lifts and the exact ten of their edge images."""
import base64
import gzip
import importlib.util
import itertools
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
P=HERE.parent/"2026-12-07-budget-guarded-ore-wings"/"check_new.py"
S=importlib.util.spec_from_file_location("prior_budget",P)
audit=importlib.util.module_from_spec(S);S.loader.exec_module(audit)
old=audit.old
e=old.edge

def main(z):
    q=z["target"];p=q["original"];h=len(p["colouring10"])
    t=q["n"];d=p["left_donor_order"];g=p["guard"];a,b=d,d+1
    n,E=old.target({"target":p});assert n==h==41
    C=q["overlaps"];assert all(u<d and u!=g and d+2<=v<n for u,v in C)
    X={v:u for u,v in C};V=set(range(n))-set(X)
    I={u:i for i,u in enumerate(sorted(V))};J=[I[X.get(u,u)] for u in range(n)]
    assert len(C)==2 and len(X)==2 and len(set(X.values()))==2 and t==n-2 and J==q["old_target_map"]
    K={e(J[u],J[v]) for u,v in E}
    assert len(K)==222 and K=={e(*f)for f in q["edges"]} and len(K)==6*t-12
    old.proper(q["colouring10"],10,t,K)
    G=old.nx.Graph(sorted(K));assert max(map(len,old.nx.find_cliques(G)))==8
    D=old.nx.Graph([f for f in E if max(f)<d]);S0=[set(S)-{g} for S in old.nx.find_cliques(D)if len(S)==8]
    assert S0 and not set.intersection(*S0)
    assert all(S&set(X.values()) for S in S0)
    V0=set(range(d+2,n))-set(X)
    R0=old.nx.Graph([f for f in E if set(f)<=V0])
    assert max(map(len,old.nx.find_cliques(R0)))>=6

    S={J[u]for u in [g,a,b,*X.values()]};assert S==set(q["separator"])
    L={J[u]for u in range(d)if u!=g}-S;R={J[u]for u in range(d+2,n)}-S
    assert L and R and set(G)==L|R|S and not L&R
    assert not any(G.has_edge(u,v) for u,v in itertools.product(L,R))
    G0=G.subgraph(S);A={e(*f) for f in G0.edges}
    assert len(A)==8 and sorted(dict(G0.degree()).values())==[3,3,3,3,4]
    fcount=0
    for i in range(1,len(A)):
        for xs in itertools.combinations(sorted(A),i):
            if old.nx.cycle_basis(old.nx.Graph(xs)) and old.nx.cycle_basis(old.nx.Graph(sorted(A-set(xs)))):
                fcount+=1
    assert fcount>0
    F,m=old.literal(z);Y=z["quotient_map"];assert set(Y)==set(range(t))
    assert {e(Y[u],Y[v])for u,v in F}==K and len(F)==len(K)
    share=[]
    for u,v in C:
        W=[]
        for i,x in enumerate(Y):
            if x!=J[u]:continue
            X0={Y[j]for f in F if i in f for j in f if j!=i}
            if X0&L and X0&R:W.append(i)
        share.append(W)
    print(t,len(K),"exact ten",z["n"],m,"physical proper-nine; real both-wing representatives",share,"interface cycle assignments",fcount)
    return sum(bool(A)for A in share)

if __name__=="__main__":
    for F in sorted(HERE.glob("lift-*.json.gz.b64")):
        z=json.loads(gzip.decompress(base64.b64decode(F.read_bytes())))
        assert main(z)>=1
