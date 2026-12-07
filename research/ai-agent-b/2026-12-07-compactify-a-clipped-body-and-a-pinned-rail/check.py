"""Replay reduced physical drawings of Agent A's exact-ten images."""
import importlib.util
import itertools
import json
from pathlib import Path
import networkx as nx

HERE=Path(__file__).resolve().parent
def edge(a,b):return tuple(sorted((a,b)))
def clique(S):return set(itertools.combinations(sorted(S),2))

def main():
    target=HERE.parent/"2026-12-07-rehost-the-selector-on-a-real-one-copy-centre"/"check.py"
    p=importlib.util.spec_from_file_location("host_audit",target)
    old=importlib.util.module_from_spec(p);p.loader.exec_module(old)
    C,restore,x,Y=old.host()
    for f in sorted(HERE.glob("literal-*.json")):
        z=json.loads(f.read_text());q=z["target"];S=z["mathematics"];E=set(map(tuple,q["edges"]))
        assert C<=E and set(S["selectors"])==set(Y)
        c=q["colouring10"]
        assert len(c)==q["n"] and all(0<=b<10 for b in c) and all(c[u]!=c[v] for u,v in E)
        if q["n"]==46:
            assert S["probe"]==x
            g=S["guard"]
            assert edge(g,x) in E
            for W,r,h in zip(S["pockets"],S["reserves"],S["holes"],strict=True):
                B=sorted(W);vm={u:i for i,u in enumerate(B)}
                G={edge(vm[u],vm[v])for u,v in E if u in vm and v in vm}
                assert len(B)>=8 and not old.base.sat_kcolour(range(len(B)),G,7)
                assert r in W and h in W
                assert {edge(x,v)for v in W if v!=r}<=(E)
                assert {edge(r,y)for y in Y}<=(E)
                assert {edge(g,v)for v in W if v!=h}<=(E)
            assert edge(*S["holes"])in E
            # Each body uses all eight non-probe hues, forcing its
            # exception to equal the same guard.
        elif q["n"]==48:
            V=dict(S["raw_roles"]);x0,h=V[0],V[1];assert x==x0 and edge(x,h)in E
            rails=set(map(tuple,S["retained_rails"])); pin=tuple(S["pin"])
            assert pin in E and h in pin and rails<=E
            choices=[]
            for i,W0 in enumerate(S["local_roles"]):
                a,b,r,g=(V[u+8*i]for u in (3,4,5,2));W={V[u]for u in W0}
                assert len(W)==8 and {a,b,r,g}<=W and {x,h}.isdisjoint(W)
                assert clique(W|{x,h})-{edge(h,a),edge(h,b),edge(x,r)}<=E
                assert {edge(r,y)for y in Y}<=E
                choices.append((a,b))
            # Each private seven-clique needs every hue except probe
            # and its own guard. Hence hinge chooses a rail port in
            # each lobe. None of the eight tuples survives.
            for row in itertools.product(*choices):
                assert any(edge(h,v)==pin for v in row) or any(e in rails for e in clique(row))
        else:
            raise AssertionError("unexpected order")
        P=[set(map(tuple,z[k]))for k in ("edges_part1","edges_part2")];F=P[0]|P[1]
        J=z["quotient_map"];c=z["colouring9"]
        assert len(c)==len(J)==z["n"] and set(J)==set(range(q["n"]))
        assert all(0<=v<9 for v in c) and all(c[u]!=c[v] for u,v in F)
        assert not P[0]&P[1] and len(F)==len(E) and {edge(J[u],J[v])for u,v in F}==E
        for U in P:
            G=nx.Graph(sorted(U));G.add_nodes_from(range(z["n"]));b,R=nx.check_planarity(G)
            assert b;R.check_structure()
        assert z["n"]<z["baseline_size"]
        print(f.name,z["baseline_size"],"to",z["n"],"proper-nine physical labels",list(map(len,P)),"exact ten",q["n"],len(E))
if __name__=="__main__":main()
