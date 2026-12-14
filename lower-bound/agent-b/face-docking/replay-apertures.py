"""Replay every strict projected cut in the 31-vertex host aperture ladder."""
from itertools import combinations, product
from pathlib import Path
import json
import sys

from replay import strengthened, rotations, clique8

def edges(d):
    n = d["n"]
    F = {tuple(z) for z in d["edges"]}
    assert len(F) == len(d["edges"])
    assert all(0 <= a < b < n for a,b in F)
    return F

def extends(E, n, b, w):
    assert len(w) == b and set(w) == set(range(9))
    assert all(w[u] != w[v] for u,v in E if v < b)
    lists = [set(range(9)) - {w[u] for u in range(b) if (u,v) in E}
             for v in range(b,n)]
    return any(all(s[u-b] != s[v-b] for u,v in E if u >= b)
               for s in product(*lists))

def replay(d):
    if len(d["edges"]) == 173:
        strengthened(d)
        return 2
    prior = d["base"]
    k = replay(prior) + 1
    n = d["n"]
    b = n - 3
    E, F = edges(prior), edges(d)
    a,x,h = d["additional"]
    assert n == prior["n"] == 34 and 0 <= a < b <= x < n and h in (0,1)
    z = a,x
    P = [{tuple(z) for z in p} for p in d["pages"]]
    assert z not in E and F == E | {z} and z in P[h]
    assert P[0] | P[1] == F and not P[0] & P[1]
    assert len(d["rot"]) == 2 and not clique8(F,n)
    for p,r in zip(P,d["rot"]):
        rotations(p,r,n)
    w,s = d["word9"], d["second_base_extension"]
    assert len(w) == len(s) == n and set(w) == set(s) == set(range(9))
    assert all(w[u] != w[v] for u,v in F)
    assert all(s[u] != s[v] for u,v in E)
    assert extends(E,n,b,s[:b]) and not extends(F,n,b,s[:b])
    U,B = d["hall_failure"]
    assert len(set(U)) > len(set(B)) and set(U) <= {0,1,2}
    assert set(B) <= set(range(9))
    assert all((set(range(9)) - {s[u] for u in range(b) if (u,b+j) in F})
               <= set(B) for j in U)
    print(f"Cut {k}: added {z}; pages {list(map(len,P))}, full nine-word valid")
    return k

if __name__ == "__main__":
    d = json.loads(Path(sys.argv[1]).read_text())
    assert d["status"] == "CONTROL"
    replay(d)
