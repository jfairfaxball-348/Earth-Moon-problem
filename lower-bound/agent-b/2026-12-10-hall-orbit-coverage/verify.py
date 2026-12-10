"""Independently check finite marker partitions, receiver vetoes and abstract orbit coverage."""
import itertools as I,base64,gzip,json
from pathlib import Path
from collections import Counter
from rotation_replay import verify_pages,edge

def covers(L,E,k):
    if len(L)<2*k:return
    if not L:
        if not k:yield ()
        return
    a,*R=L
    if len(L)>2*k:
        for z in covers(R,E,k):
            yield ((a,),*z)
    if k:
        for b in R:
            if (a,b) not in E:
                for z in covers([u for u in R if u!=b],E,k-1):
                    yield ((a,b),*z)

def type_of(p):
    R=set(range(6,11));Y={11,12,13,14}
    s,a=next((next(iter(set(t)&R)),set(t)&Y) for t in p if len(set(t)&R)==1)
    return s,(-1 if not a else 12 if 12 in a else 11)

def attach(U,L,E):
    def visit(S,c):
        if not S:return True
        P=[(len(L[v]-{c[u]for u in c if edge(u,v) in E}),v) for v in S]
        _,v=min(P)
        for x in L[v]-{c[u]for u in c if edge(u,v) in E}:
            if visit(S-{v},dict(c)|{v:x}):return True
        return False
    return visit(set(U),{})

if __name__=="__main__":
    p=Path(__file__).with_name("probes.json")
    X=json.loads(gzip.decompress(base64.b64decode(json.loads(p.read_text())["data"])))
    assert len(X)==31
    M=set(range(15));K=set(range(6));R=set(range(6,11));Y={11,12,13,14}
    base=None;union=set();costs=[];sizes=[]
    for name,d in X.items():
        n=d["n"];E=verify_pages(d);assert set(d["marks"])==M
        B={p for p in E if set(p)<=M}
        if base is None:
            base=B;assert len(B)==68
            assert all(p in B for H in (K,Y) for p in I.combinations(sorted(H),2))
            assert all((u,v) in B for u in K for v in R)
            assert all((u,v) not in B for u in K for v in Y)
            assert all(sum(edge(a,b) in B for b in R-{a})==2 for a in R)
            assert all(any(p in B for p in I.combinations(t,2)) for t in I.combinations(sorted(M),3))
            assert {tuple(u for u in sorted(R) if (u,v) in B) for v in (11,13,14)}=={(6,7,9)}
            assert tuple(u for u in sorted(R) if (u,12) in B)==(7,9,10)
            P=list(covers(sorted(M),B,6));T=Counter(type_of(p) for p in P)
        assert B==base
        w=d["word9"];assert len(w)==n and all(w[a]!=w[b]for a,b in E)
        U=set(range(n))-M;A={u:{v for v in M if edge(u,v)in E}for u in U}
        Q=set()
        for z in P:
            L={u:{j for j,S in enumerate(z) if not A[u].intersection(S)} for u in U}
            if not attach(U,L,E):Q.add(z)
        assert len(Q)==d["blocked"];union|=Q;sizes.append(len(Q));costs.append(len(E)-len(B)-6*len(U))
    assert len(P)==2760 and len(T)==9 and len(union)==688 and {type_of(p)for p in union}==set(T)
    assert max(sizes)==104 and min(costs)==5 and 6*len(M)-12-len(base)==10
    print(len(X), "individual biplanar probes;",len(union),"actual vetoes; all",len(T),"orbits covered in the abstract")
    print("min module slack cost", min(costs), "; marker slack",6*len(M)-12-len(base),"; largest individual veto",max(sizes))
