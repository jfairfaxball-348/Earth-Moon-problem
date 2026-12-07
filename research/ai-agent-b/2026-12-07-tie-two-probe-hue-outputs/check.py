"""Check actual two-reserve arms, joined outputs, and the exact lower bound."""
import importlib.util
import json
from pathlib import Path

import networkx as nx

D=Path(__file__).resolve().parent
def e(u,v):return tuple(sorted((u,v)))
def pages(z):
    P=[set(map(tuple,z[f"edges_part{i}"]))for i in (1,2)]
    n=z["n"];F=P[0]|P[1];c=z["colouring9"]
    assert n==len(c) and all(0<=a<9 for a in c) and all(c[u]!=c[v]for u,v in F)
    assert not P[0]&P[1]
    for W in P:
        G=nx.Graph(sorted(W));G.add_nodes_from(range(n))
        good,rotation=nx.check_planarity(G)
        assert good
        rotation.check_structure()
    return P,F

def main():
    source=D.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"/"check.py"
    spec=importlib.util.spec_from_file_location("prior",source)
    old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
    C,R,x0,Y0=old.host()
    pure=json.loads((D/"literal-two-output-pair.json").read_text())
    W,E=pages(pure)
    assert pure["n"]==23 and len(E)==117 and tuple(pure["output_bridge"]) in W[pure["bridge_page"]]
    for t in (pure["left"],pure["right"]):
        P,F=pages(t);x,o=t["probe"],t["output"]
        assert t["n"]==12 and len(F)==58 and e(x,o)not in F
        assert t["cofacial_probe_output"]
        for k in t["cofacial_probe_output"]:
            assert nx.check_planarity(nx.Graph(P[k]|{e(x,o)}))[0]
        V=set(range(12))-{x,o}
        assert {e(o,v)for v in V}<=F and {e(x,v)for v in V-set(t["reserves"])}<=F
        M={u:i for i,u in enumerate(sorted(V))}
        assert not old.base.sat_kcolour(range(10),{e(M[u],M[v])for u,v in F if u in V and v in V},7)
    for p in sorted(D.glob("docked-*.json")):
        z=json.loads(p.read_text());q=z["target"];F=set(map(tuple,q["edges"]))
        x=q["probe"];Y=q["selectors"];H={tuple(f)for f in q["host_edges"]}
        assert (C|R)<=H|{e(x,y)for y in Y}
        outputs=[]
        for part in q["parts"]:
            V=sorted(part["body"]);o=part["output"];rr=part["reserves"]
            assert len(V)==10 and len(rr)==2 and set(rr)<=set(V) and o not in V
            assert {e(r,y)for y in Y for r in rr}<=H
            assert {e(o,v)for v in V}<=F and {e(x,v)for v in set(V)-set(rr)}<=F
            M={u:i for i,u in enumerate(V)}
            assert not old.base.sat_kcolour(range(10),{e(M[u],M[v])for u,v in F if u in M and v in M},7)
            outputs.append(o)
        assert e(*outputs)==tuple(q["bridge"]) and e(*outputs)in F
        # The probe matches a selector, and both eight-bodies avoid
        # its hue. Their respective outputs therefore share that
        # hue, but the actual output edge forbids this.
        c=q["colouring10"];assert len(c)==q["n"] and all(0<=a<10 for a in c) and all(c[u]!=c[v]for u,v in F)
        P,S=pages(z);J=z["quotient_map"]
        assert len(J)==z["n"] and set(J)==set(range(q["n"])) and len(S)==len(F)
        assert {e(J[u],J[v])for u,v in S}==F
        print(p.name,q["n"],len(F),"exact ten; physical", z["n"],list(map(len,P)),"proper nine")
if __name__=="__main__":main()
