"""Regenerate the actual rooted separation formulas and replay their proofs."""
import argparse
import importlib.util
import networkx as nx
from pysat.solvers import Solver
import itertools
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))

def roles(q,target):
    E={e(*f)for f in q["edges"]}
    assert len(E)==262 and q["n"]==46
    g=q["guard"]
    fixed,*holes=q["new_star"]
    assert {e(fixed,h)for h in holes} <= E
    S=[]
    for u,v,B in q["forbid_exterior"]:
        V=set(B);assert len(V)==9 and {u,v}<=V
        missing=set(itertools.combinations(sorted(V),2))-E
        if missing=={e(u,v)}:
            S.append((u,v,V))
        else:
            assert target in holes and {g,*holes}<=V and fixed not in V
            assert missing=={e(g,h)for h in holes}
            S.append((g,target,V))
    assert len(S)==3 and sum(e(u,v)==e(g,fixed)for u,v,B in S)==1
    return E,S

def formula(q,target):
    E,S=roles(q,target)
    V=set(range(q["n"]));a={f:i for i,f in enumerate(sorted(E),1)}
    i=len(a);C=[]
    for s,t,B in S:
        for sign in (1,-1):
            W=(V-B)|{s,t};g={}
            for u in sorted(W):
                i+=1;g[u]=i
            C += [[g[s]],[-g[t]]]
            for (u,v),k in a.items():
                if {u,v}<=W:
                    C += [[-sign*k,g[u],-g[v]],[-sign*k,-g[u],g[v]]]
    return i,C

def verify_repair():
    p=HERE/"literal-moved-gap.json"
    if not p.is_file():return
    src=HERE.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"/"check.py"
    sp=importlib.util.spec_from_file_location("prior",src)
    old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
    E0,R0,_,_=old.host()
    z=json.loads(p.read_text());q=z["target"];E={e(*f)for f in q["edges"]};H={e(*f)for f in q["centre_edges"]}
    g=q["guard"];x=q["old_probe"];y=q["new_probe"]
    assert E0|R0<=H|{e(y,w)for w in q["new_menu"]}
    assert x==14 and {w for w in range(x)if e(x,w)not in H}==set(q["old_menu"])
    assert not old.base.sat_kcolour(range(x),{f for f in H if max(f)<x},8)
    assert {e(g,w)for w in set(q["new_menu"])|set(q["old_menu"])}<=H
    B=q["right_source"];M={int(u):w for u,w in q["right_map"].items()}
    a,b=map(M.get,B["spine"][1:]);c,d=map(M.get,B["deleted_ore_edge"]);A=set(map(M.get,B["common_body"]))
    assert {x,y}<=A and (c==x or d==x or c==y or d==y)
    assert {e(*f)for f in itertools.combinations(sorted(A),2)}-E=={e(c,d)}
    assert e(a,b) in E and e(g,x) not in E and e(g,y) not in E
    h,*holes=q["new_star"]
    for j,V in enumerate(B["private_decks"]):
        W=set(map(M.get,V));p0={h}if j==0 else set(holes)
        assert len(W)==6 and p0<=W and not W&A
        assert set(itertools.combinations(sorted(W),2))<=E
        assert all(sum(e(u,v)in E for v in (c,d))==1 for u in W)
        assert {e(p,u)for p in (a,b)for u in A|W|{g}}<=E
        assert {e(g,u)for u in (A|W)-{x,y,*p0}}<=E
    assert {e(h,v)for v in holes}<=E
    # Each Ore body requires seven hues, none from its two actual
    # poles. The guard hue cannot be on either virtual spoke's probe.
    # It has to occur on the fixed hole and one of its adjacent holes.
    c=q["colouring10"];assert len(c)==q["n"] and all(0<=u<10 for u in c) and all(c[a]!=c[b]for a,b in E)
    Q=[set(map(tuple,z[f"edges_part{i}"]))for i in (1,2)];F=Q[0]|Q[1];J=z["quotient_map"]
    assert not Q[0]&Q[1]and len(J)==z["n"] and set(J)==set(range(q["n"])) and len(F)==len(E)
    assert {e(J[u],J[v])for u,v in F}==E
    c=z["colouring9"];assert len(c)==len(J) and all(0<=i<9 for i in c) and all(c[u]!=c[v]for u,v in F)
    for W in Q:
        G=nx.Graph(sorted(W));G.add_nodes_from(range(len(J)));ok,rot=nx.check_planarity(G);assert ok;rot.check_structure()
    outcomes=[]
    for u in holes:
        _,F=formula(q,u)
        with Solver(name="g4",bootstrap_with=F)as S:
            outcomes.append(S.solve())
    assert all(outcomes)
    print("Moved gap:",q["n"],len(E),"exact ten; actual",z["n"],list(map(len,Q)),"proper nine; all separation scopes SAT")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--drat",default="drat-trim")
    args=p.parse_args()
    exe=shutil.which(args.drat)
    if not exe: raise SystemExit("Pass --drat PATH to an independent drat-trim executable.")
    q=json.loads((HERE/"closed-star-46-262.json").read_text())
    with tempfile.TemporaryDirectory() as d:
        for u in q["new_star"][1:]:
            n,C=formula(q,u)
            assert len(C)==2272
            f=Path(d)/f"avoid-{u}.cnf"
            f.write_text(f"p cnf {n} {len(C)}\n"+"".join(" ".join(map(str,R))+" 0\n"for R in C))
            r=subprocess.run([exe,str(f),str(HERE/f"avoid-{u}.drat")],text=True,capture_output=True,check=True)
            assert "s VERIFIED" in r.stdout
            print(f"protected hole {u}: independently verified contradiction in necessary separation formula")
    verify_repair()
if __name__=="__main__":main()
