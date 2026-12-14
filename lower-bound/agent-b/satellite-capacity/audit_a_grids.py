"""Independent colour and page audits of A's two exact-ten grids."""
import argparse, base64, json, zlib
from itertools import combinations
from pathlib import Path
import networkx as nx
from satellite_capacity import ledger,verify

def e(u,v):
    return (min(u,v),max(u,v))
def clique(U):
    return set(combinations(sorted(U),2))
def pages(d,full):
    n=d["n"];E=set(map(tuple,d["edges"]))
    assert len(E)==len(d["edges"]) and all(0<=a<b<n for a,b in E)
    P=[set(map(tuple,q))for q in d["pages"]]
    assert len(P)==2 and not P[0]&P[1]
    assert (P[0]|P[1])<=E and ((P[0]|P[1])==E)==full
    if not full:
        U=set(map(tuple,d["unplaced"]))
        assert not U&(P[0]|P[1]) and U|P[0]|P[1]==E
    for p in P:
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(p)
        assert nx.check_planarity(G)[0]
    w=d["word9" if full else "word10"]
    assert len(w)==n and set(w)==set(range(9 if full else 10)) and all(w[u]!=w[v]for u,v in E)
    return E

def assignments(n,F):
    C=(0,1,2,4,6,7,8,9)
    assert clique(C)<=F
    L=[[]for _ in range(n)]
    for u,v in F:L[u].append(v);L[v].append(u)
    w=[-1]*n;banned=[[0]*9 for _ in range(n)]
    for c,u in enumerate(C):
        w[u]=c
        for v in L[u]:banned[v][c]+=1
    U=[u for u in range(n)if w[u]<0]
    def visit():
        if not U:
            yield tuple(w);return
        i=min(range(len(U)),key=lambda i:(sum(x==0 for x in banned[U[i]]),-len(L[U[i]]),-U[i]))
        u=U.pop(i)
        for c in (c for c,b in enumerate(banned[u])if not b):
            w[u]=c
            for v in L[u]:banned[v][c]+=1
            yield from visit()
            for v in L[u]:banned[v][c]-=1
        w[u]=-1;U.insert(i,u)
    yield from visit()

def audit_grid(d):
    E=pages(d,False)
    n=d["n"];N=d.get("body_n",21)
    F={(u,v)for u,v in E if v<N}
    probes=[];B=set()
    for P in d["panels"]:
        g=P["guard"];A=tuple(P["ports"]);U=set(P["clique"]);V=set(P["cycle"])
        H=U|V
        assert len(U)==len(V)==5 and len(H)==10 and not H&set(range(N))
        R={(u,v)for u,v in E if u in V and v in V}
        assert len(R)==5 and all(sum(v in h for h in R)==2 for v in V)
        assert (clique(U)|{e(u,v)for u in U for v in V})<=E
        assert e(g,A[0])in F and all(e(g,u)in E for u in H) and all(any(e(t,u)in E for t in A)for u in H)
        probes.append(A);B.update((g,*A))
    seen=0
    for w in assignments(N,F):
        seen+=1
        assert any(w[a]==w[b]==w[c]for a,b,c in probes)
    assert seen
    board=list(range(N)) if n==831 else sorted(B)
    q=verify(n,d["edges"],{"board":board})
    print("verified exact ten and nonbiplanar",n,len(E),seen,q,flush=True)
    return {"board":board,"ledger":q}
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("grid831",type=Path)
    p.add_argument("packet181",type=Path)
    a=p.parse_args()
    d=json.loads(zlib.decompress(base64.b85decode(a.packet181.read_text().strip())))
    for kind in ("pins","nonuniform"):
        for t in d[kind]:
            pages(t,True);print("native pages",t["n"],len(t["edges"]),flush=True)
    pages(d["quiet_cone"],True);print("native pages",d["quiet_cone"]["n"],len(d["quiet_cone"]["edges"]),flush=True)
    audit_grid(json.loads(a.grid831.read_text()))
    for t in d["targets"]:audit_grid(t)
