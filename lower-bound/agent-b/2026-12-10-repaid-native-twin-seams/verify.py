"""Stdlib replay: actual planar rotations, nine-colour words and matching room budgets."""
from functools import lru_cache
import itertools as I
import json
from pathlib import Path
from rotation_replay import edge, verify_pages

def best_room(allowed,edges):
    @lru_cache(None)
    def alpha(S):
        if not S:
            return 0
        # Standard include/exclude recurrence on the actual induced graph.
        u=max(S,key=lambda a:sum(edge(a,b) in edges for b in S if b!=a))
        R=tuple(v for v in S if v!=u)
        return max(alpha(R),1+alpha(tuple(v for v in R if edge(u,v) not in edges)))
    return alpha(tuple(sorted(allowed)))

def check(d):
    n=d["n"];E=verify_pages(d)
    M=set(d["marker"]);X=set(d["authority"]);Y=set(d["brake"]);U=set(range(n))-M
    assert M==X|Y and not X&Y and X==set(range(11)) and 3<=len(Y)<=4
    assert all(p in E for p in I.combinations(sorted(Y),2))
    assert all(any(p in E for p in I.combinations(s,2)) for s in I.combinations(sorted(M),3))
    A=set(range(6));B=tuple(range(6,11))
    assert all((a,b) in E for a,b in I.combinations(sorted(A),2))
    assert all((a,b) in E for a in A for b in B)
    assert all(sum(edge(a,b) in E for b in B if b!=a)==2 for a in B)
    # Thus X is K6 join C5; every putative 9-colouring uses all 9 colours on X.
    r=tuple(d["reserve"])
    assert r in set(map(tuple,d["pages"][d["reserve_owner"]])) and set(r)<=U
    def word(w,F):
        assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b] for a,b in F)
    word(d["before"],E-{r})
    assert d["before"][r[0]]==d["before"][r[1]]
    word(d["after"],E)
    W=set(d.get("charged",[]));assert W<=U
    tags=[(u,) for u in sorted(M)]+[p for p in I.combinations(sorted(M),2) if p not in E]
    rooms={p:best_room({u for u in U-W if all(edge(v,u) not in E for v in p)},E) for p in tags}
    k=len(M)-9
    @lru_cache(None)
    def max_cover(S,left):
        if len(S)<2*left:return -1000
        if not S:return 0 if not left else -1000
        u,*R=S
        values=[]
        if len(S)>2*left and u not in Y:
            values.append(rooms[u,]+max_cover(tuple(R),left))
        if left:
            for v in R:
                if (u,v) in rooms:
                    values.append(rooms[u,v]+max_cover(tuple(a for a in R if a!=v),left-1))
        return max(values,default=-1000)
    cap=max_cover(tuple(sorted(M)),k)+len(W)
    assert cap==d["capacity"]
    if "banks" in d:
        S=[set(x) for x,R,h in d["banks"]];L=[tuple(R) for x,R,h in d["banks"]];F=set(d["fill"])
        assert set.union(*S)==M and sum(map(len,S))==len(M) and S[-1]==Y
        assert set.union(F,*[set(p) for p in L])==U and len(U)==8+len(F)
        assert all(p in E for p in L) and all(edge(a,u) in E for K,P in zip(S,L) for a in K for u in P)
        tips=[P[0] for P in L[:3]];mates=[P[1] for P in L[:3]]
        assert all(p in E for p in I.combinations(tips,2))
        assert all(p in E for p in I.combinations(sorted(F),2))
        assert all(edge(a,b) in E for a in mates for b in F)
        assert all(rooms[p]<=3 for p in tags)
        # Inactive singleton tags in Y may not be counted.
        assert all(rooms[p]<=2 for p in tags if len(p)==2 and set(p)&Y)
    print(d["id"], n, list(map(len,d["pages"])), "exterior", len(U), "room budget", cap)

if __name__=="__main__":
    for d in json.loads(Path(__file__).with_name("certificate.json").read_text()):
        check(d)
    packet=json.loads(Path(__file__).with_name("certificate.json").read_text())
    for a,b,edge_deleted,u in [(packet[0],packet[1],(7,30),30),(packet[3],packet[4],(7,19),19)]:
        E=verify_pages(a);F=verify_pages(b);z=a["n"]
        assert b["n"]==z+1 and edge_deleted in E and E-F=={edge_deleted}
        N={y if x==u else x for x,y in E-{edge_deleted} if u in (x,y)}
        assert F-E=={(v,z) for v in N|{u}}
    assert [d["capacity"] for d in packet]==[22,23,22,23,24,23,22]
    assert all(d["marker"]==packet[0]["marker"] for d in packet)
    for indexes in ((0,1,2),(3,4,5,6)):
        fst=packet[indexes[0]];M=set(fst["marker"])
        E={p for p in verify_pages(fst) if set(p)<=M}
        for i in indexes[1:]:
            d=packet[i]
            assert d["reserve"]==fst["reserve"]
            assert {p for p in verify_pages(d) if set(p)<=M}==E
