"""Replay lower bounds and shortened actual labels on both live interfaces."""
import importlib.util
import itertools
import json
from pathlib import Path
import networkx as nx
D=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def at_least(V,E,k,check):
    T={v:i for i,v in enumerate(sorted(V))}
    return not check(range(len(T)),{e(T[u],T[v])for u,v in E if u in T and v in T},k-1)
def main():
    s=importlib.util.spec_from_file_location("prior",D.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"/"check.py")
    a=importlib.util.module_from_spec(s);s.loader.exec_module(a)
    C,R,x0,Y0=a.host();solve=a.base.sat_kcolour
    for p in sorted(D.glob("literal-*.json")):
        z=json.loads(p.read_text());q=z["target"];E=set(map(tuple,q["edges"]))
        if q["n"]==43:
            x,g=q["safe_roles"][:2];Y=q["new_selector"];assert C|R<=E|{e(x,y)for y in Y}
            B0={u for f in q["local"] for u in f}-{x,g};B1=set(q["other_pocket"])-{x,g}
            H=[]
            for B,r in ((B0,q["reserved"]),(B1,27)):
                assert r in B and at_least(B,E,8,solve)
                assert {e(x,u)for u in B-{r}}<=E and {e(r,y)for y in Y}<=E
                H.append({u for u in B if e(g,u)not in E})
            assert e(x,g)in E and [len(A)for A in H]==[2,2]
            assert {e(u,v)for u in H[0] for v in H[1]}==set(map(tuple,q["four_cross"]))<=E
            # Both bodies avoid x's hue, so each must put g's hue
            # on an exception. The four crossbar edges forbid this.
        else:
            x=q["probe"];Y=q["selectors"];H=set(map(tuple,q["old_edges"]))
            assert C|R<=H|{e(x,y)for y in Y}
            s0=q["gate_branch"];s1=q["multi_branch"]
            assert set(Y)=={s0["selector"],*s1["ports"]}
            for Z,S in ((s0,[s0["selector"]]),(s1,s1["ports"])):
                F=set(map(tuple,Z["edges"]));B=set(Z["donor"])
                assert F<=E and len(B)==11 and at_least(B,F,9,solve)
                for y in S:assert all(e(x,u)in F or e(y,u)in F for u in B)
        c=q["colouring10"];assert len(c)==q["n"] and all(0<=a<10 for a in c) and all(c[u]!=c[v]for u,v in E)
        P=[set(map(tuple,z[k]))for k in ("edges_part1","edges_part2")];F=P[0]|P[1];J=z["quotient_map"]
        assert not P[0]&P[1] and len(F)==len(E) and len(J)==z["n"] and set(J)==set(range(q["n"]))
        assert {e(J[u],J[v])for u,v in F}==E
        c=z["colouring9"];assert len(c)==len(J) and all(0<=a<9 for a in c) and all(c[u]!=c[v]for u,v in F)
        for W in P:
            G=nx.Graph(sorted(W));G.add_nodes_from(range(len(J)));ok,rot=nx.check_planarity(G);assert ok;rot.check_structure()
        print(p.name,q["n"],len(E),"exact ten, actual",z["n"],list(map(len,P)),"proper nine")
if __name__=="__main__":main()
