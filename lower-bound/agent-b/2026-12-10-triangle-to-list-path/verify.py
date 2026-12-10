"""Replay the actual triangle-to-list-tree rewrites and every marker mode."""
from pathlib import Path
from collections import Counter
import itertools as I,json
from rotation_replay import verify_pages,edge

def covers(L,E,k):
    if len(L)<2*k:return
    if not L:
        if not k:yield ()
        return
    u,*R=L
    if len(L)>2*k:
        for p in covers(R,E,k):yield ((u,),*p)
    if k:
        for v in R:
            if (u,v)not in E:
                for p in covers([a for a in R if a!=v],E,k-1):yield ((u,v),*p)

def allowed(P,N):
    a={v:c for c,t in enumerate(P)for v in t}
    return {u:set(range(9))-{a[v]for v in T}for u,T in N.items()}

def ext(U,L,E):
    if not U:return True
    u=min(U,key=lambda v:len(L[v]))
    for c in L[u]:
        H={v:L[v]-({c}if edge(u,v)in E else set())for v in U if v!=u}
        if ext(U-{u},H,E):return True
    return False

def ck(d,old):
    n=d["n"];E=verify_pages(d);T={tuple(p)for p in d["tree"]};M=set(d["marks"]);U=set(range(n))-M
    assert M==set(range(15)) and n==18 and len(T)==2 and T=={p for p in E if set(p)<=U}
    O=verify_pages(old);assert old["n"]==18 and set(old["marks"])==M
    r=tuple(d["reserve"]);drop=tuple(d["old_removed"]);added=set(map(tuple,d["added"]))
    assert O-E=={drop}and E-O==added and all(p[1]<n and p[0]in M and p[1]in U for p in added)
    assert r in T and r in set(map(tuple,d["pages"][d["reserve_owner"]]))
    X=set(range(6));R=set(range(6,11));Y=set(range(11,15));G={p for p in E if set(p)<=M}
    assert all(p in E for Z in (X,Y) for p in I.combinations(sorted(Z),2))
    assert all((a,b)in E for a in X for b in R)
    assert all(sum(edge(a,b)in E for b in R if b!=a)==2 for a in R)
    assert all(any(p in G for p in I.combinations(q,2))for q in I.combinations(sorted(M),3))
    c0=d["rank9_before"];assert set(c0)==set(range(9))and c0[r[0]]==c0[r[1]]and all(c0[a]!=c0[b]for a,b in E-{r})
    w=d["word9"];assert set(w)==set(range(9))and all(w[a]!=w[b]for a,b in E)
    t=tuple(map(tuple,d["target"]));h={tuple(p):x for p,x in d["hues"]};assert set(h)==T
    N={u:{v for v in M if (v,u)in E}for u in U};A={u:{v for v in M if (v,u)in O}for u in U}
    L=allowed(t,N)
    assert all(L[u]=={h[p]for p in T if u in p}and len(L[u])==sum(u in p for p in T)for u in U)
    total=Counter();hits=set();previous=set();pures=set();found=False
    for q in covers(sorted(M),G,len(M)-9):
        j=tuple(sorted(tuple(sorted(p))for p in q))
        if j==t:found=True
        S=allowed(q,N);Z=allowed(q,A)
        if not ext(U,Z,O):previous.add(j)
        if not ext(U,S,E):
            hits.add(j)
            if all(ext(U-{u},S,E)for u in U):pures.add(j)
        singleton=next(next(iter(set(p)&R))for p in q if len(set(p)&R)==1)
        yr=next((min(set(p)&Y)for p in q if set(p)&Y and set(p)&R),-1)
        total[singleton,yr]+=1
    assert found and t in pures and sum(total.values())==2760 and len(hits)==d["blocked"]
    assert d["comparison"]==[len(previous),len(hits),len(pures),len(hits-previous),len(previous-hits)]
    print(d["source"],n,list(map(len,d["pages"])),len(hits),"blocked;",len(pures),"genuine path vetoes;",len(hits-previous),"new vs predecessor")

if __name__=="__main__":
    for d in json.loads(Path(__file__).with_name("certificate.json").read_text()):
        ck(d["path"],d["triangle"])
