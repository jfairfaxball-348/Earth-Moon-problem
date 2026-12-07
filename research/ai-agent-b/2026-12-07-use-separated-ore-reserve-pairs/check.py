"""Independent checks of the separated reserve pairs."""
import importlib.util
import json
from pathlib import Path
import networkx as nx
HERE=Path(__file__).resolve().parent
def e(a,b):return tuple(sorted((a,b)))
def pages(z):
    P=[set(map(tuple,z[f"edges_part{i}"]))for i in (1,2)]
    E=P[0]|P[1];n=z["n"];c=z["colouring9"]
    assert not P[0]&P[1] and len(c)==n and all(0<=a<9 for a in c) and all(c[u]!=c[v]for u,v in E)
    for W in P:
        G=nx.Graph(sorted(W));G.add_nodes_from(range(n))
        b,r=nx.check_planarity(G);assert b;r.check_structure()
    return P,E
def main():
    src=HERE.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"/"check.py"
    s=importlib.util.spec_from_file_location("source_selector",src);old=importlib.util.module_from_spec(s);s.loader.exec_module(old)
    C,R,x0,Y0=old.host()
    A=json.loads((HERE/"literal-ore-output-pair.json").read_text());P0,F0=pages(A)
    assert A["n"]==29 and len(F0)==153 and tuple(A["output_bridge"])in P0[A["bridge_page"]]
    for k in ("left","right"):
        B=A[k];P,F=pages(B);n=B["n"];x,o=B["probe"],B["output"]
        assert n==15 and len(F)==76 and B["cofacial_probe_output"] and e(*B["reserves"]) not in F
        for j in B["cofacial_probe_output"]:
            assert nx.check_planarity(nx.Graph(P[j]|{e(x,o)}))[0]
        W=set(range(n))-{x,o};assert len(B["reserves"])==2 and set(B["reserves"])<=W
        D={u:i for i,u in enumerate(sorted(W))}
        assert {e(o,v)for v in W}<=F and {e(x,v)for v in W-set(B["reserves"])}<=F
        assert not old.base.sat_kcolour(range(len(W)),{e(D[u],D[v])for u,v in F if u in D and v in D},7)
    z=json.loads((HERE/"literal-docked-54-303.json").read_text());q=z["target"];x=q["probe"];Y=q["selectors"];E=set(map(tuple,q["edges"]));H=set(map(tuple,q["host_edges"]))
    assert C|R<=H|{e(x,y)for y in Y}
    outs=[];Rs=[]
    for p in q["parts"]:
        W=set(p["body"]);o=p["output"];S=set(p["reserves"])
        assert len(W)==13 and len(S)==2 and S<=W and o not in W
        assert {e(u,y)for u in S for y in Y}<=H
        assert {e(o,u)for u in W}<=E and {e(x,u)for u in W-S}<=E
        D={u:i for i,u in enumerate(sorted(W))}
        assert not old.base.sat_kcolour(range(len(W)),{e(D[u],D[v])for u,v in E if u in D and v in D},7)
        outs.append(o);Rs.append(S)
    assert not set.intersection(*Rs) and tuple(q["bridge"])==e(*outs) and e(*outs)in E
    c=q["colouring10"];assert len(c)==q["n"] and all(0<=i<10 for i in c)and all(c[u]!=c[v]for u,v in E)
    # In any 9-word each eight-body avoids the common probe hue;
    # the two outputs then both have that hue but are adjacent.
    P,F=pages(z);J=z["quotient_map"]
    assert set(J)==set(range(q["n"])) and len(J)==z["n"] and len(F)==len(E)
    assert {e(J[u],J[v])for u,v in F}==E
    print(q["n"],len(E),"exact ten; physical",z["n"],list(map(len,P)),"proper nine")
if __name__=="__main__":main()
