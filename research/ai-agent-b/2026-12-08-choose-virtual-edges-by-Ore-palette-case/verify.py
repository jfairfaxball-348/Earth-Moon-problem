"""Check the literal Ore-mode certificate, with no graph or SAT dependencies."""
from itertools import combinations
import json
import sys

def e(u, v):
    return tuple(sorted((u, v)))

def clique(a):
    return set(combinations(sorted(a), 2))

def covered(pair, groups, E):
    return all(any(e(v, z) in E for v in pair for z in G) for G in groups)

def check(n, edges, frame, h, t, x, y, split, exhaustive=True):
    E = {e(*ab) for ab in edges}
    h, t, frame, split = map(set, (h, t, frame, split))
    assert all(0 <= a < b < n for a,b in E)
    assert len(h) == 9 and len(t) == 8 and not h & t and {x,y} <= h and x != y
    assert split and split < t
    assert clique(h) - {e(x,y)} <= E and clique(t) <= E
    assert all(e(x if k in split else y,k) in E for k in t)
    groups = [[(u,) for u in h], [(u,) for u in t] + [(x,y)]]
    S = [T for T in combinations(sorted(frame),3) if not clique(T) & E]
    case_edges = [{f for f in clique(frame) if covered(f, G, E)} for G in groups]
    if exhaustive:
        assert len(frame)>=19
    assert all(clique(T) & F for T in S for F in case_edges)
    strict = [T for T in S if not any(covered(f,[(z,) for z in h|t],E) for f in clique(T))]
    return case_edges,strict

def local_example():
    h,t,x,y,split=set(range(9)),set(range(9,17)),0,1,{9,10,11,12}
    E=clique(h)-{e(x,y)}|clique(t)|{e(x if k in split else y,k) for k in t}
    E|={e(17,k)for k in [0,2,9]}|{e(18,k)for k in h-{0,2}}|{e(19,k)for k in t-{9}}
    C,S=check(20,E,[17,18,19],h,t,x,y,split,exhaustive=False)
    assert C==[{(17,18)},{(17,19)}] and S==[(17,18,19)]
    print("Local independent triple: strictly different virtual pairs in the two Ore modes.")

if __name__=="__main__":
    local_example()
    for name in sys.argv[1:]:
        with open(name) as f:
            q=json.load(f)
        E=q["target"]
        rho=q["rank_proof"]
        m=rho["mapa"]
        h,t,s=([m[u]for u in rho[field]]for field in ["head","tail","split"])
        x,y=[m[u]for u in rho["removed"]]
        W,S=check(q["n"],E,q["frame_vertices"],h,t,x,y,s)
        assert S
        k=q["colouring10"]
        assert len(k)==q["n"] and all(0<=c<10 for c in k) and all(k[u]!=k[v] for u,v in E)
        print(q["n"],len(E),"exact ten by Ore modes; full-coverage misses",S)
