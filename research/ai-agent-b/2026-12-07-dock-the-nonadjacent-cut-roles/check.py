"""Replay the nonadjacent-cut connector and its literal lifts."""
import importlib.util
import json
from pathlib import Path
import networkx as nx

D=Path(__file__).resolve().parent
def edge(u,v):return tuple(sorted((u,v)))

def main():
    src=D.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"/"check.py"
    s=importlib.util.spec_from_file_location("known_selectors",src)
    old=importlib.util.module_from_spec(s);s.loader.exec_module(old)
    H,R,x0,Y0=old.host()
    for source in sorted(D.glob("literal-*.json")):
        z=json.loads(source.read_text());q=z["target"];E=set(map(tuple,q["edges"]));x=q["probe"];Y=q["selectors"]
        C=set(map(tuple,q["old_edges"]));assert H|R<=C|{edge(x,y)for y in Y}
        one=q["gate_branch"];group=q["multi_branch"]
        assert set(Y)=={one["selector"],*group["ports"]} and len(Y)==len(group["ports"])+1
        assert edge(*one["gates"]) not in E
        assert len(set(one["gates"]) & set(z["actual_close_roles"])) >= 1
        for V,Z in ((one,[one["selector"]]),(group,group["ports"])):
            F=set(map(tuple,V["edges"]));S=sorted(V["donor"]);D0={u:i for i,u in enumerate(S)}
            assert F<=E and len(S)==(14 if V is one else 11) and set(S).isdisjoint({x,*Y})
            B={edge(D0[u],D0[v])for u,v in F if u in D0 and v in D0}
            assert not old.base.sat_kcolour(range(len(S)),B,8)
            for y in Z:
                assert all(edge(x,u)in F or edge(y,u)in F for u in S)
        # The selector relation forces one equality. In whichever
        # responsible arm, that equality deprives an exact-nine donor
        # of one hue, even when several terminals share the donor.
        c=q["colouring10"];assert len(c)==q["n"] and all(0<=a<10 for a in c) and all(c[u]!=c[v]for u,v in E)
        P=[set(map(tuple,z[k]))for k in ("edges_part1","edges_part2")];F=P[0]|P[1];J=z["quotient_map"]
        assert len(J)==z["n"] and set(J)==set(range(q["n"])) and not P[0]&P[1] and len(F)==len(E)
        assert {edge(J[u],J[v])for u,v in F}==E
        c=z["colouring9"];assert len(c)==len(J) and all(0<=a<9 for a in c) and all(c[u]!=c[v]for u,v in F)
        for W in P:
            G=nx.Graph(sorted(W));G.add_nodes_from(range(len(J)))
            b,r=nx.check_planarity(G);assert b;r.check_structure()
        print(source.name,q["n"],len(E),"exact ten; physical",z["n"],list(map(len,P)),"proper nine")
if __name__=="__main__":main()
