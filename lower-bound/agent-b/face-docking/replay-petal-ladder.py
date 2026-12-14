"""Standard-library replay of A's graft and the four exact refinements."""
from itertools import product
from pathlib import Path
import json
import sys
from replay import rotations, clique8, check_chain

here=Path(__file__).resolve().parent
host=json.loads((here/"native-triangle.json").read_text())["host"]
b=host["n"]
H=set(map(tuple,host["edges"]))
check_chain(host,H,b) # each nine-critical Hajós factor forces nine

def options(E,T,w,n):
    assert len(w)==b and set(w)==set(range(9))
    assert all(w[u]!=w[v] for u,v in H)
    L=[set(range(9))-{w[u] for u in range(b) if (u,v) in E} for v in range(b,n)]
    return sum(all(z[u-b]!=z[v-b] for u,v in T) for z in product(*L))

def check(d):
    n=d["n"]; E=set(map(tuple,d["edges"]))
    assert d["status"]=="CONTROL" and n==38 and d["board_n"]==b==31
    assert len(E)==len(d["edges"]) and all(0<=u<v<n for u,v in E)
    assert H=={(u,v) for u,v in E if v<b}
    T={(u,v) for u,v in E if u>=b}
    assert T=={z for i in range(3) for z in ((b,b+2*i+1),(b,b+2*i+2),(b+2*i+1,b+2*i+2))}
    P=[set(map(tuple,s)) for s in d["pages"]]
    assert len(P)==len(d["rot"])==2 and P[0]|P[1]==E and not P[0]&P[1]
    for a,r in zip(P,d["rot"]):rotations(a,r,n)
    assert not clique8(E,n)
    w=d["word9"];assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v] for u,v in E)
    if "base" not in d:
        s=d["blocked_word"]
        assert not options(E,T,s,n)
        assert all(options(E,T-{z},s,n)==8 for z in T)
        print("Agent A graft",n,len(E),list(map(len,P)),"all nine comparison edges essential")
        return E
    old=check(d["base"])
    a,v,h=d["additional"]
    assert 0<=a<b<=v<n and h in (0,1) and E==old|{(a,v)} and (a,v) not in old and (a,v) in P[h]
    s=d["base_extension"]
    assert len(s)==n and set(s)==set(range(9)) and all(s[u]!=s[v] for u,v in old)
    assert options(old,T,s[:b],n)>0 and options(E,T,s[:b],n)==0
    print("Agent B cut",a,v,n,len(E),list(map(len,P)),"strict projection and full nine verified")
    return E

if __name__=="__main__":
    check(json.loads(Path(sys.argv[1]).read_text()))
