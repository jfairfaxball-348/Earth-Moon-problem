"""Necessary per-face capacity and alternation for a fixed connected board drawing."""
from itertools import combinations
from functools import lru_cache

def e(u,v):
    return (u,v) if u<v else (v,u)

def components(V,E):
    U=set(V);adj={u:[]for u in V}
    for u,v in E:
        if u in adj and v in adj:adj[u].append(v);adj[v].append(u)
    C=[]
    while U:
        z=min(U);U.remove(z);T=[z]
        for u in T:
            for v in adj[u]:
                if v in U:U.remove(v);T.append(v)
        C.append(set(T))
    return C

def faces(B,E,R):
    assert len(B)>=3 and len(components(B,E))==1
    D={(u,v)for u,v in E for u,v in ((u,v),(v,u))}
    assert all(len(R[u])==len(set(R[u])) for u in B)
    assert {(u,v)for u in B for v in R[u]}==D
    F=[]
    while D:
        x,y=t=min(D);W=[]
        while (x,y) in D:
            D.remove((x,y));W.append(x);x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
        assert (x,y)==t
        F.append(W)
    assert len(B)-len(E)+len(F)==2 and all(len(W)>=3 for W in F)
    return F

def alternating(W,A,B):
    if len(set(W))!=len(W):return False
    a=[i for i,t in enumerate(W)if t in A]
    b=[i for i,t in enumerate(W)if t in B]
    for i,j in combinations(a,2):
        if set(b)&set(range(i+1,j)) and any(t<i or t>j for t in b):
            return True
    return False

def data(n,E,B,R):
    E=set(map(tuple,E));B=set(B);V=set(range(n));assert B<=V and all(0<=u<v<n for u,v in E)
    E0={z for z in E if set(z)<=B};F=faces(B,E0,R)
    C=components(V-B,E);loc={u:i for i,U in enumerate(C)for u in U}
    W=[1-3*len(U)for U in C];K=[set()for U in C]
    for u,v in E-E0:
        c=loc[u]if u in loc else loc[v]
        W[c]+=1
        if u in B:K[c].add(u)
        if v in B:K[c].add(v)
    S=list(map(set,F));D=[tuple(i for i,Q in enumerate(S)if N<=Q)for N in K]
    return F,C,W,K,D

def check(n,E,B,R,limit=100000):
    F,C,W,K,D=data(n,E,B,R);b=len(F)
    if any(not q for q in D):return 'EXCLUDED',None
    order=sorted(range(len(C)),key=lambda i:(len(D[i]),-W[i],i))
    @lru_cache(None)
    def clash(f,a,c):
        return len(set(F[f]))==len(F[f]) and (len(K[a]&K[c])>=3 or alternating(F[f],K[a],K[c]))
    load=[0]*b;used=[[]for _ in F];answer=[None]*len(C);steps=0
    def go(k):
        nonlocal steps
        steps+=1
        if steps>limit:return None
        if k==len(C):return all(w<=len(f)-2 for w,f in zip(load,F))
        # Negative weights can rescue an overloaded partial face.
        opt=[sum(W[i]for i in order[k:]if W[i]<0 and h in D[i])for h in range(b)]
        if any(load[h]+opt[h]>len(F[h])-2 for h in range(b)):return False
        i=order[k]
        for h in D[i]:
            if any(clash(h,a,i)for a in used[h]):continue
            load[h]+=W[i];used[h].append(i);answer[i]=h
            s=go(k+1)
            if s is None or s:return s
            load[h]-=W[i];used[h].pop();answer[i]=None
        return False
    r=go(0)
    return ('PASSES',answer)if r else ('UNKNOWN' if r is None else 'EXCLUDED',None)

if __name__=="__main__":
    import argparse,json
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("chart",type=Path);p.add_argument("--prefix",type=int,required=True);p.add_argument("--limit",type=int,default=100000)
    args=p.parse_args();d=json.loads(args.chart.read_text());B=set(range(args.prefix))
    for i,(E,R)in enumerate(zip(d["pages"],d.get("rot",d.get("rotations")))):
        E0={tuple(z)for z in E if set(z)<=B}
        if len(B)<3 or len(components(B,E0))!=1:
            print(f"page {i}: NOT APPLICABLE (board must be connected, with at least three vertices)");continue
        status,assignment=check(d["n"],E,B,[[v for v in row if v in B]for row in R[:len(B)]],args.limit)
        print(f"page {i}: {status}",assignment if assignment is not None else "")
