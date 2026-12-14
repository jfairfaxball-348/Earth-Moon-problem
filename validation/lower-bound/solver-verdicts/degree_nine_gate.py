"""Static colour gate for one connected degree-at-most-nine exterior."""
import argparse
from itertools import combinations
import json
from pathlib import Path

def edges(d):
    E={tuple(e)for e in d["edges"]}
    assert len(E)==len(d["edges"]) and all(0<=u<v<d["n"]for u,v in E)
    return E

def adj(n,E):
    A=[set()for _ in range(n)]
    for u,v in E:A[u].add(v);A[v].add(u)
    return A

def cliques(A):
    def go(R,P,X):
        if not P and not X:
            yield R
            return
        p=max(P|X,key=lambda t:len(A[t]&P))
        for u in sorted(P-A[p]):
            yield from go(R|{u},P&A[u],X&A[u])
            P.remove(u);X.add(u)
    return list(go(set(),set(range(len(A))),set()))

def board(d):
    n=d["n"];E=edges(d);W=d["words"];A=adj(n,E)
    assert all(len(w)==n and set(w)==set(range(9))and all(w[u]!=w[v]for u,v in E)for w in W)
    assert all(any(w[u]==w[v]for w in W)for u,v in combinations(range(n),2)if (u,v)not in E)
    C=cliques(A);assert max(map(len,C))<=7
    for S in C:
        for u in set(range(n))-S:
            assert any(all(w[u]!=w[v]for v in S)for w in W)
    return E,W,C

def gate(d,base):
    B,W,_=board(base);m=base["n"];n=d["n"];E=edges(d);A=adj(n,E)
    if n<=m or B!={z for z in E if z[1]<m}:return "OUT-OF-SCOPE"
    U=set(range(m,n))
    if any(len(A[v])>9 for v in U):return "OUT-OF-SCOPE"
    R={m};Q=[m]
    for u in Q:
        for v in (A[u]&U)-R:R.add(v);Q.append(v)
    if R!=U:return "OUT-OF-SCOPE"
    # Every K9 meets the exterior, whose vertices have degree at most nine.
    K=next((sorted((v,*S)) for v in sorted(U) for S in combinations(sorted(A[v]),8)
            if all(x in A[y] for x,y in combinations(S,2))),None)
    if K is not None:return {"verdict":"CONTAINS_K9","clique":K}
    return {"verdict":"NINE_COLOURABLE_THEOREM","board":m,"connected_exterior_size":n-m}

def selftest(d):
    B,W,C=board(d)
    n=d["n"];D={"n":n+2,"edges":sorted(B|{(n,n+1)}|{(u,v)for v in (n,n+1)for u in range(8)})}
    assert gate(D,d)["verdict"]=="NINE_COLOURABLE_THEOREM"
    S=next(C0 for C0 in C if len(C0)==7)
    T={"n":n+3,"edges":sorted(B|set(combinations(range(n,n+3),2))|{(u,v)for v in range(n,n+3)for u in S})}
    assert gate(T,d)["verdict"]=="CONTAINS_K9"
    assert gate({"n":n+2,"edges":sorted(B)},d)=="OUT-OF-SCOPE"
    print(f"{n}/{len(B)}: {len(W)} proper words, {len(C)} maximal cliques, {sum(n-len(x)for x in C)} palette separations")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--bases",type=Path,default=Path(__file__).with_name("degree-nine-board-words.json"))
    p.add_argument("--target",type=Path)
    args=p.parse_args()
    for d in json.loads(args.bases.read_text()):
        if args.target:print(gate(json.loads(args.target.read_text()),d))
        else:selftest(d)
