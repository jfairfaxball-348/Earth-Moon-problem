"""Verify the new sparse wings independently of the construction search."""
import argparse
import base64
import gzip
import importlib.util
import itertools
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
old_path = HERE.parent / "2026-12-07-reseat-two-guarded-Ore-wings" / "audit.py"
spec = importlib.util.spec_from_file_location("prior_ore_audit", old_path)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)

def sat_kcolour(nodes, edges, k):
    from pysat.solvers import Solver
    nodes=list(nodes)
    def var(u,c):
        return 1+k*u+c
    assert nodes==list(range(len(nodes)))
    G=old.nx.Graph();G.add_nodes_from(nodes);G.add_edges_from(edges)
    clique=max(old.nx.find_cliques(G),key=len)
    if len(clique)>k:
        return False
    F=[]
    for u in nodes:
        X=[var(u,c) for c in range(k)]
        F.append(X)
        F.extend([-x,-y] for x,y in itertools.combinations(X,2))
    F.extend([-var(u,c),-var(v,c)] for u,v in edges for c in range(k))
    F.extend([var(u,c)] for c,u in enumerate(clique))
    with Solver(name="g4",bootstrap_with=F) as solver:
        return solver.solve()

def trusted_network(d):
    folder=HERE.parent/"2026-12-07-build-k8-free-ore-cones"
    prior=importlib.util.spec_from_file_location("prior_hajos_audit",folder/"audit.py")
    auditor=importlib.util.module_from_spec(prior)
    prior.loader.exec_module(auditor)
    raw=json.loads(gzip.decompress(base64.b64decode((folder/f"literal-no-K8-{d}-{5*d-7}.json.gz.b64").read_bytes())))
    P,n=auditor.network(raw)
    assert n==d and P==auditor.pages(raw)
    return set.union(*P)

def audit_kcolour(nodes,edges,k):
    V=list(nodes)
    if len(V)==40:
        # The prior labelled 40-donor is an iterated Hajós join of the
        # exact-nine K3 + six-Ore atom. Its reconstruction is independent.
        assert k==8 and edges==trusted_network(40)
        return False
    return sat_kcolour(V,edges,k)

old.kcolour=audit_kcolour


def audit(f, euler):
    z=json.loads(gzip.decompress(base64.b64decode(f.read_bytes())))
    u,layer_counts=old.literal(z)
    n,E=old.target(z)
    M=z["quotient_map"]
    assert len(M)==z["n"] and set(M)==set(range(n))
    assert {old.edge(M[a],M[b]) for a,b in u} == E and len(u)==len(E)
    q=z["target"]; d=q["left_donor_order"];g=q["guard"];left={f for f in E if f[1]<d}
    assert len(left)<=5*d-7
    assert all(g in C for C in old.nx.find_cliques(old.nx.Graph(sorted(left))) if len(C)==8)
    G=old.nx.Graph(sorted(E))
    A=[set(C) for C in old.nx.enumerate_all_cliques(G) if len(C)==7]
    B=[set(C) for C in old.nx.find_cliques(G) if len(C)==8]
    for u,v in itertools.combinations(range(n),2):
        if G.has_edge(u,v): continue
        C=set(G[u])&set(G[v]);D=set(G[u])|set(G[v])
        R=[W for W in A if W<=C]
        assert not any(not W&Z for W,Z in itertools.combinations(R,2))
        assert not any(Z<=D and not W&Z for W in R for Z in B)
    if euler:
        raw=f"{n} {len(E)}\n"+"".join(f"{u} {v}\n" for u,v in sorted(E))
        out=subprocess.run([str(euler.resolve())],input=raw,text=True,capture_output=True,check=True).stdout
        assert out.startswith("NO_DENSITY_VIOLATION ")
        print("induced Euler passes",out.strip().split()[-1],"wedges")
    print("exact",n,len(E),"left capacity slack",5*d-7-len(left),"actual proper-nine",z["n"],layer_counts)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--euler",type=Path);a=p.parse_args()
    for f in sorted(HERE.glob("new-wing-*.json.gz.b64")):
        audit(f,a.euler)
