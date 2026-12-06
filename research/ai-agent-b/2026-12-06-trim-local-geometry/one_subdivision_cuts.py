"""Necessary planar-page SAT cuts: K3,3 and K5 with one subdivided edge.

The compact K3,3 encoding reuses honest common-neighbour and pair literals.
If a partial branch t completes its third edge to S via x, S cannot have two
common neighbours other than x. Ordinary K3,3 forbids three common neighbours.
All tests refer to literal edges of the specified page host.
"""
import collections
import itertools as it
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def append_cuts(C,n,A,*,native=False,include_k5=True,include_present=False,
                id_pool=None,missing_target=None,extend_distance_three=True):
    I=id_pool if id_pool is not None else IDPool(start_from=C.nv+1)
    V=set(range(n));N=[set() for _ in range(n)]
    for u,v in A:
        assert u<v and 0<=u<v<n
        N[u].add(v);N[v].add(u)
    def edge(u,v):
        return A[min(u,v),max(u,v)]
    stat=collections.Counter()
    def cap(L):
        if len(L)<3:return
        if native:
            C.atmosts.append([L,2]);C.nv=max(C.nv,max(L))
        else:C.extend(CardEnc.atmost(L,2,vpool=I,encoding=EncType.seqcounter).clauses)
    for S in it.combinations(sorted(V),3):
        T=set(S);W=N[S[0]]&N[S[1]]&N[S[2]]
        if len(W)<2:continue
        rows=[]
        for u in S:
            a,b=sorted(T-{u})
            for t in sorted((N[a]&N[b])-T):
                if not include_present and t in N[u]:continue
                if missing_target is not None and (min(u,t),max(u,t)) not in missing_target:continue
                for x in sorted((N[t]&N[u])-T-{t}):
                    Z=W-{x,t}
                    if len(Z)>=2:
                        rows.append((u,t,(x,),(a,b)))
                if extend_distance_three and not ((N[t]&N[u])-T):
                    for x in sorted(N[u]-T-{t}):
                        for y in sorted((N[x]&N[t])-T-{t,x}):
                            if len(W-{t,x,y})>=2:
                                rows.append((u,t,(x,y),(a,b)))
        if not rows:continue
        J={v:I.id() for v in sorted(W)}
        cap(list(J.values()))
        B=I.id()
        for v,q in J.items():
            C.append([q,*(-edge(u,v) for u in S)])
        for qa,qb in it.combinations(J.values(),2):C.append([-qa,-qb,B])
        for u,t,P,(a,b) in rows:
            route=(u,*P,t)
            L=[-B,-edge(a,t),-edge(b,t),*(-edge(x,y) for x,y in zip(route,route[1:]))]
            for q in (*P,t):
                if q in J:L.append(J[q])
            # In default mode t is not a common neighbour. With t in W,
            # admitting exceptional joined neighbours only weakens this cut.
            C.append(L)
        stat['k33_anchor_triples']+=1
        stat['k33_subdivision_conditions']+=len(rows)
        stat['k33_length_three_paths']+=sum(len(P)==2 for _,_,P,_ in rows)
    if include_k5:
        for S in it.combinations(sorted(V),5):
            T=set(S);D=list(it.combinations(S,2))
            M=[e for e in D if e not in A]
            if len(M)>1 or (not M and not include_present):continue
            for u,v in M or D:
                if missing_target is not None and (u,v) not in missing_target:continue
                L=[-A[e] for e in D if e!=(u,v)]
                for x in sorted((N[u]&N[v])-T):
                    C.append([*L,-edge(u,x),-edge(v,x)])
                    stat['k5_subdivision_conditions']+=1
    return dict(stat)
