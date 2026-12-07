"""Independent replay of three selector branches and the physical drawing."""
import importlib.util
import json
from pathlib import Path
import networkx as nx
H=Path(__file__).resolve().parent
def e(u,v):return tuple(sorted((u,v)))
def main():
    ref=H.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"/"check.py"
    s=importlib.util.spec_from_file_location("host",ref)
    a=importlib.util.module_from_spec(s);s.loader.exec_module(a)
    C,R,x,Y=a.host()
    z=json.loads((H/"literal-90-526.json").read_text());q=z["target"];E=set(map(tuple,q["edges"]))
    assert C<=E and Y==set(q["selectors"]) and x==q["probe"]
    base=26; seen=set()
    for y,W,path,_ in q["each_branch"]:
        assert y in Y and y not in seen
        seen.add(y)
        n=26 if path else 12
        U=set(range(base,base+n))|set(W);base+=n
        if path:
            assert tuple(path) in E
            G=nx.Graph(f for f in E if set(f)<=U and f!=tuple(path));G.add_nodes_from(U);G.remove_nodes_from(W)
            V=[set(C0)|set(W) for C0 in nx.connected_components(G)]
            assert len(V)==2
        else:
            V=[U]
        holes=[]
        for A in V:
            assert len(A)==14
            D={u:j for j,u in enumerate(sorted(A))}
            F={e(D[u],D[v])for u,v in E if u in A and v in A}
            assert not a.base.sat_kcolour(range(14),F,8)
            holes.extend(v for v in A if e(v,x)not in E and e(v,y)not in E)
        assert set(holes)==set(path or ())
        if path:
            assert len(holes)==2 and all(len(set(holes)&A)==1 for A in V)
    assert seen==Y and q["n"]==base==90 and len(E)==526
    c=q["colouring10"];assert len(c)==90 and all(0<=i<10 for i in c) and all(c[u]!=c[v]for u,v in E)
    # A proper nine-word chooses one selector same as x. That arm
    # either covers a whole nine-donor or forces both adjacent holes.
    P=[set(map(tuple,z[f"edges_part{i}"]))for i in (1,2)];F=P[0]|P[1];J=z["quotient_map"]
    assert len(J)==z["n"] and set(J)==set(range(90)) and not P[0]&P[1] and len(F)==len(E)
    assert {e(J[u],J[v])for u,v in F}==E
    c=z["colouring9"];assert len(c)==len(J) and all(0<=i<9 for i in c) and all(c[u]!=c[v]for u,v in F)
    for W in P:
        G=nx.Graph(sorted(W));G.add_nodes_from(range(len(J)))
        ok,rot=nx.check_planarity(G);assert ok;rot.check_structure()
    print("90/526 exact ten; 101 physical labels, proper nine",list(map(len,P)))
if __name__=="__main__":main()
