"""Replay the two virtual guard spokes and the two-probe arms."""
import importlib.util
import itertools
import json
from pathlib import Path
import networkx as nx

HERE=Path(__file__).resolve().parent
def edge(a,b):return tuple(sorted((a,b)))
def clique(U):return set(itertools.combinations(sorted(U),2))
def pages(z):
    P=[set(map(tuple,z[k]))for k in ("edges_part1","edges_part2")]
    assert not P[0]&P[1]
    for W in P:
        G=nx.Graph(sorted(W)); G.add_nodes_from(range(z["n"]))
        good,rot=nx.check_planarity(G)
        assert good;rot.check_structure()
    F=P[0]|P[1]
    c=z["colouring9"];assert len(c)==z["n"] and all(0<=a<9 for a in c) and all(c[u]!=c[v] for u,v in F)
    return F,P

def main():
    route=HERE.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"/"check.py"
    sp=importlib.util.spec_from_file_location("prior_host",route)
    old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
    C, R, _, _ = old.host()

    z=json.loads((HERE/"two-virtual-guard-spokes.json").read_text())
    q=z["target"];E=set(map(tuple,q["edges"]));H=set(map(tuple,q["centre_edges"]))
    g,x,y=(q[k]for k in ("guard","old_probe","new_probe"));U,V=q["old_menu"],q["new_menu"]
    assert C|R<=H|{edge(y,v)for v in V}
    assert x==14 and set(range(x))-{u for u in range(x)if edge(x,u)in H}==set(U)
    assert not old.base.sat_kcolour(range(x),{f for f in H if max(f)<x},8)
    assert all(edge(g,v)in H for v in set(U)|set(V))
    s=q["right_source"];M={int(k):v for k,v in q["right_map"].items()}
    a,b=map(M.get,s["spine"][1:]);A=set(map(M.get,s["common_body"]));c,d=map(M.get,s["deleted_ore_edge"])
    assert a!=b and edge(a,b) in E and {x,y}<=A-{c,d}
    assert len(A)==7 and (E&clique(A))==clique(A)-{edge(c,d)}
    holes=set(map(M.get,s["holes"]))
    for W,p0 in zip(s["private_decks"],s["holes"],strict=True):
        B=set(map(M.get,W));p=M[p0]
        assert len(B)==6 and len(B&A)==0 and clique(B)<=E
        assert all(sum(edge(v,t)in E for t in (c,d))==1 for v in B)
        assert all(edge(pole,v)in E for pole in (a,b) for v in A|B|{g})
        assert all(edge(g,v)in E for v in (A|B)-{x,y,p})
    assert len(holes)==2 and edge(*holes) in E
    assert edge(g,x) not in E and edge(g,y) not in E
    # A six-word on either Ore body would have c=d and put all six
    # hues on its adjacent private K6. Thus each body needs seven.
    # Both avoid the two adjacent pole hues. The guard and the two
    # probes differ via the selector menus, so the private holes
    # must take the guard hue, but the holes have a real edge.
    c=q["colouring10"];assert len(c)==q["n"] and all(0<=a<10 for a in c) and all(c[u]!=c[v] for u,v in E)
    F,P=pages(z);J=z["quotient_map"];assert len(F)==len(E) and set(J)==set(range(q["n"]))
    assert {edge(J[u],J[v])for u,v in F}==E
    print(q["n"],len(E),"exact ten;",z["n"],list(map(len,P)),"physical proper nine")
    for f in sorted(HERE.glob("literal-*-arm.json")):
        a0=json.loads(f.read_text());F,P=pages(a0)
        B=set(map(tuple,a0["base_edges"]));n=14
        assert a0["n"]==16 and set(a0["split_probes"])=={14,15}
        assert B=={f for f in F if max(f)<14}
        assert not old.base.sat_kcolour(range(n),B,8)
        H=set(a0["holes"]);assert len(H)<=1
        assert H==set(range(n))-{u for u in range(n)if edge(u,14)in F or edge(u,15)in F}
        assert edge(14,15)not in F
        # The core needs all nine hues. If the probes are equal,
        # the full arm is impossible, and the clipped arm must use
        # their hue at its one physically uncovered vertex.
        print(f.name,len(F),list(map(len,P)),"literal; uncovered",sorted(H))
if __name__=="__main__":main()
