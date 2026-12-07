"""Verify connectivity and clique premises of the cone-transfer closures."""
import base64
import itertools as it
import gzip
import json
from pathlib import Path
import networkx as nx

HERE=Path(__file__).resolve().parent

def load(path):
    w=json.loads(gzip.decompress(base64.b64decode(path.read_bytes())))
    return w.get("lift",w)["target"]

def check(q):
    n=q["n"];d=q["left_donor_order"];g=q["guard"];a,b=d,d+1
    D=set(range(d));O=set(range(d+2,n));S={g,a,b};E={tuple(sorted(f))for f in q["edges"]}
    L={f for f in E if set(f)<=D|S};R={f for f in E if set(f)<=O|S}
    assert L|R==E and L&R=={tuple(sorted((g,a))),tuple(sorted((g,b)))}
    assert len(O|S)==16 and len(R)==82 and 82-(3*16-6)==40>3*15-6
    W=set(range(n-6,n))|S
    assert {tuple(f)for f in it.combinations(sorted(W),2)}-{(a,b)}<=R
    assert (a,b) not in E
    B=nx.Graph([f for f in L if set(f)<=D])
    A=next(sorted(C) for C in nx.find_cliques(B) if len(C)==8)
    for u in D-{g}:
        assert sum(tuple(sorted((u,t)))in L for t in (a,b))==1
    print(n,len(E),"closed; left K8:",A)

if __name__=="__main__":
    for folder,name in [
        ("2026-12-07-reseat-two-guarded-Ore-wings","wing-34-185"),
        ("2026-12-07-budget-guarded-ore-wings","new-wing-41-226"),
        ("2026-12-07-budget-guarded-ore-wings","new-wing-48-267"),
    ]:
        check(load(HERE.parent/folder/(name+".json.gz.b64")))
