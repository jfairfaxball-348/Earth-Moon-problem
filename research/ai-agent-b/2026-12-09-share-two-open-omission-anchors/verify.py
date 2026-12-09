import itertools as I
import json
import runpy
from pathlib import Path

D=Path(__file__).resolve().parent
v=runpy.run_path(str(D.parent/"2026-12-08-build-a-clique-seven-odd-residual-ring"/"verify.py"))
e=v["edge"];cl=v["clique"]
for x in json.loads((D/"certificate.json").read_text()):
    n=x["n"]; P=list(map(v["edges"],x["pages"]))
    assert not (P[0]&P[1])
    F=P[0]|P[1]
    for p,r in zip(P,x["rotations"]):
        v["planar"](n,p,r)
    a,b=x["raw"]; m={int(u):w for u,w in x["map"].items()}
    g0={u:u for u in set(range(14))-{12}}
    assert set(m)==set(g0) and len(set(m.values()))==13
    H=set(range(12))&{m[u] for u in range(12)}
    X=set(a["split"]);Y={m[u] for u in b["split"]}
    assert X&Y==H=={3,7}
    B=set()
    for r,g in [(a,g0),(b,m)]:
        S,T=map(set,r["panels"]); c=r["centre"]; u,w=r["bridge"]
        assert S|T==set(range(12)) and len(S)==len(T)==9
        assert c in S&T and u in S-T and w in T-S
        # Each split Hajós body is rank at least nine: two K9-e
        # panels would force both bridge ends to match the centre in eight.
        body=(cl(S)-{e(c,u)})|(cl(T)-{e(c,w)})|{e(u,w)}
        B|={e(g[u],g[w]) for u,w in body}
        B|={e(g[13],g[u]) for u in set(range(12))-set(r["split"])}
    h,j=x["heavy"]; L=x["low"]
    assert [h,j]==[13,m[13]] and h!=j
    assert cl(X)|cl(Y)<=B
    assert n==24+len(L)
    B|=cl(L)|{e(u,w) for u,w in I.product(L,X|Y)}
    guard=set()
    if "guard" in x:
        a,b=x["guard"]
        assert (a in X-Y and b in Y-X) or (b in X-Y and a in Y-X)
        guard.add(e(a,b))
    assert F==B|guard
    # Every hue occurs in each body; each heavy must choose one
    # omitted site in its own four-clique. Shared anchors cannot
    # agree with another choice; only private/private pairs can flex.
    wanting=set()
    for a,b,c in I.product(X,Y,range(2)):
        if (c==int(a==b) if H&{a,b} else not c or e(a,b) not in F):
            wanting.add(f"{a},{b},{c}")
    assert len(wanting)==20-len(guard) and set(x["table"])==wanting
    for mode,w in x["table"].items():
        a,b,c=map(int,mode.split(","))
        v["proper"](F,w,n,9)
        assert w[a]==w[h] and w[b]==w[j] and (w[h]==w[j])==bool(c)
    print(n,len(F),list(map(len,P)),len(wanting),"exact modes; exact nine")
