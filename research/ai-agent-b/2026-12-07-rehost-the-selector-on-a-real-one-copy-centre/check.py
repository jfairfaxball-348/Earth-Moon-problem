"""Independently check the smaller uncovered arm and whole-graph colour argument."""
import base64
import gzip
import importlib.util
import itertools
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent

def module(name,path):
    p=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(p);p.loader.exec_module(m)
    return m

base=module("budget",HERE.parent/"2026-12-07-budget-guarded-ore-wings"/"check_new.py")
atom=module("ore",HERE.parent/"2026-12-07-build-k8-free-ore-cones"/"audit.py")
old=base.old
e=old.edge

def load(f):
    return json.loads(gzip.decompress(base64.b64decode(f.read_bytes())))

def host():
    z=load(HERE/"host-source.json.gz.b64")
    old.literal(z)
    q=z["target"];n=q["n"];assert n==26 and z["n"]==27
    M=z["quotient_map"];assert M[:n]==list(range(n))
    A={e(*f) for f in q["edges"]}
    assert len(A)==141 and not base.sat_kcolour(range(n),A,9)
    old.proper(q["colouring10"],10,n,A)
    W=[{e(*f) for f in z[k]} for k in ("edges_part1","edges_part2")]
    F=set.union(*W)
    assert {e(M[u],M[v]) for u,v in F}==A and len(F)==len(A)
    C={f for f in F if n not in f}
    R={e(M[u],M[v]) for (u,v) in F if n in (u,v)}
    assert C|R==A and not C&R
    x=M[n];Y={u if v==x else v for u,v in R}
    assert (x,Y)==(19,{17,20,21})
    return C,R,x,Y

def audit(z,C,R,x,Y,D,anchors):
    q=z["target"];n=q["n"];w=q["shared_role"];g=q["guard"]
    assert (q["probe"],set(q["selectors"]))==(x,Y)
    assert (q["n"],g)==(39,38)
    m,r,h=[q[k] for k in ("body_joint","body_reserve","body_deleted_anchor")]
    assert {m,r,h}==anchors
    I={int(u):v for u,v in q["body_map"].items()}
    assert set(I)==set(range(14))-{h} and I[m]==w
    assert set(I.values())=={w}|set(range(26,38)) and w<26 and w not in Y|{x}
    B={e(I[u],I[v]) for u,v in D if h not in (u,v)}
    E={e(*f) for f in q["edges"]}
    assert C=={e(*f) for f in q["centre_edges"]}
    assert R=={e(*f) for f in q["centre_restored_edges"]}
    assert C|B|{e(g,x)}|{e(g,I[u]) for u in I}|{e(x,I[u]) for u in I if u!=r}|{e(y,I[r]) for y in Y}==E
    # A nine-word on C has x=some selector. Its body must avoid
    # that hue and g's hue. B is K2 joined to the six-Ore atom.
    old.proper(q["colouring10"],10,n,E)
    assert not any(len(A)>=9 for A in old.nx.find_cliques(old.nx.Graph(sorted(E))))
    # Crucial geometry change: after deleting w, a merged arm is
    # exactly the already realised literal 14/65 K3 + Ore6 donor.
    N=I|{m:x,h:g}
    D0={e(N[u],N[v]) for u,v in D}
    for y in Y:
        U=(set(I.values())-{w})|{x,g,y}
        J=lambda u: x if u==y else u
        B0={e(J(u),J(v))for u,v in E if {u,v}<=U}
        assert B0==D0
    F,sz=old.literal(z);L=z["quotient_map"]
    assert len(set(L))==n and set(L)==set(range(n))
    assert {e(L[u],L[v])for u,v in F}==E and len(F)==len(E)
    centre=set(range(26))-{w};body=set(I.values())-{w}
    W=[]
    for i,u in enumerate(L):
        if u!=w:continue
        A={L[j]for f in F if i in f for j in f if j!=i}
        if A&centre and A&body:W.append(i)
    assert W
    reserve=I[r]
    S=[]
    for i,u in enumerate(L):
        if u!=reserve:continue
        A={L[j]for f in F if i in f for j in f if j!=i}
        if Y<=A and A&body:S.append(i)
    assert S
    print(n,len(E),"exact ten; physical proper nine",z["n"],sz,"true joint",W,"actual reserve with all selectors",S)

if __name__=="__main__":
    C,R,x,Y=host()
    p=HERE.parent/"2026-12-07-draw-the-six-ore-donor"/"literal-14-65.json"
    _,D,A=atom.atom(json.loads(p.read_text()))
    for t in sorted(HERE.glob("rehosted-*.json.gz.b64")):audit(load(t),C,R,x,Y,D,A)
