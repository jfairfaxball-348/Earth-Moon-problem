"""Append the necessary page-0 triangulation on its saturated shore."""
from itertools import combinations

def add(d,mask,top,pins=(),local=None):
    E=sorted(map(tuple,d['edges']));n=d['n'];x=7
    J={e:i+1 for i,e in enumerate(E)}
    A={v for v in range(n) if mask>>v&1}|{x}
    B=(set(range(n))-A)|{x}
    sub=lambda S:[e for e in E if set(e)<=S]
    shores=sorted([A,B],key=len);s,S=shores
    Q=sub(S);F=sub(s)
    assert len(F)<=3*len(s)-6 and len(Q)>=3*len(S)-6 and len(F)+3*len(S)-6==60
    C=[[-J[e]]for e in F];C.extend([J[e]]for e in E if e not in Q and e not in F)
    D={e for e in Q if J[e] not in pins}
    N={v:sorted(w for w in S if (min(v,w),max(v,w)) in D)for v in S}
    W={(a,b):[]for u,v in sorted(D)for a,b in [(u,v),(v,u)]}
    triangles=[]
    for a,b,c in combinations(sorted(S),3):
        if (a,b)not in D or (a,c)not in D or (b,c)not in D:continue
        for T in ((a,b,c),(a,c,b)):
            top+=1;k=top;triangles.append((T,k))
            for u,v in zip(T,T[1:]+T[:1]):
                W[u,v].append(k);C.append([-k,-J[tuple(sorted((u,v)))]])
    for (a,b),L in W.items():
        C.append([J[tuple(sorted((a,b)))],*L])
        C.extend([-u,-v]for u,v in combinations(L,2))
    # A plane triangulation has degree at least three here.
    for v in sorted(S):
        L=[-J[tuple(sorted((v,u)))]for u in N[v]]
        if len(L)<3:C.append([])
        else:C.extend([u for u in L if u not in z]for z in combinations(L,2))
    if local:
        top,L=local.extend(sorted(D),[t for t,k in triangles],{e:-J[e]for e in D},dict(triangles),top);C+=L
    return top,C

