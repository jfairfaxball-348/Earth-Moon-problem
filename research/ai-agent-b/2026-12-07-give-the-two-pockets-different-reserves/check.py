"""Replay two actual reserves and the pinned bridge separately from their images."""
import importlib.util
import itertools
import json
from pathlib import Path

import networkx as nx

HERE = Path(__file__).resolve().parent
def edge(a,b):
    assert a != b
    return tuple(sorted((a,b)))

def clique(U):
    return set(itertools.combinations(sorted(U),2))

def main():
    source = HERE.parent / "2026-12-07-rehost-the-selector-on-a-real-one-copy-centre" / "check.py"
    spec = importlib.util.spec_from_file_location("old_selector", source)
    audit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit)
    C, restored, _, _ = audit.host()

    for f in sorted(HERE.glob("literal-*.json")):
        z = json.loads(f.read_text())
        q = z["target"]
        x, g, w = (q[k] for k in ("probe","guard","joint"))
        Y,R,H = (q[k] for k in ("selectors","reserves","holes"))
        E = {tuple(f) for f in q["edges"]}
        B = {tuple(f) for f in q["host_edges"]}
        assert (C | restored) <= B | {edge(x,y) for y in Y}
        assert len(set(R))==2 and all(edge(r,y) in B for r in R for y in Y)
        E0 = B | {edge(*H)}
        for i,V in enumerate(q["pockets"]):
            r,h = R[i],H[i]
            assert len(V)==10 and {x,g,w,r,h} <= set(V)
            assert set(V) - {x,g} <= set(range(q["n"]))
            E0 |= clique(V)-{edge(x,r),edge(g,h)}
        assert E0==E
        c = q["colouring10"]
        assert len(c)==q["n"] and all(0<=a<10 for a in c) and all(c[u]!=c[v] for u,v in E)
        # Logical lower bound: x matches some y. Each body's eight-clique
        # then uses every non-x hue. g is adjacent to x and all but its
        # hole in each body, so the literal hole edge is monochromatic.
        P = [{tuple(f) for f in z[key]} for key in ("edges_part1","edges_part2")]
        F = P[0]|P[1]
        J = z["quotient_map"]
        assert not P[0]&P[1] and len(F)==len(E)
        assert len(J)==z["n"] and set(J)==set(range(q["n"]))
        assert {edge(J[u],J[v]) for u,v in F}==E
        for U in P:
            G = nx.Graph()
            G.add_nodes_from(range(z["n"]))
            G.add_edges_from(U)
            good, rotation = nx.check_planarity(G)
            assert good
            rotation.check_structure()
        c = z["colouring9"]
        assert len(c)==z["n"] and all(0<=a<9 for a in c) and all(c[u]!=c[v] for u,v in F)
        j=next(j for j,W0 in enumerate(P) if any(edge(J[u],J[v])==edge(*H) for u,v in W0))
        assert R[0]!=R[1]
        for i,r in enumerate(R):
            reach = [{J[b] if a==k else J[a] for a,b in F if k in (a,b)} for k,v in enumerate(J) if v==r]
            other_pocket = set(q["pockets"][1-i])
            private = set(q["pockets"][i])-other_pocket-{r}
            assert any(set(Y)<=A and A&private for A in reach)
        print(f.name, "exact ten", q["n"],len(E),
              "physical proper nine",z["n"],list(map(len,P)),"bridge page",j+1)
if __name__ == "__main__":
    main()
