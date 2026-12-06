"""Exact profile deck for a three-K9 chain with disjoint middle deletions."""
import itertools as it

def old_edge(u,v):
    return (u,v) if u<v else (v,u)

def raw_lift(n,E,groups):
    N=[set() for _ in range(n)]
    for u,v in E:N[u].add(v);N[v].add(u)
    used=set();U=E.copy()
    for i,S in enumerate(groups):
       assert not (used&S) and not any(old_edge(u,v) in E for u,v in it.combinations(sorted(S),2))
       used|=S
       W=set().union(*(N[u] for u in S))
       U.update((v,n+i) for v in W)
    apex=n+len(groups)
    U.update((v,apex) for v in range(apex) if v not in used)
    return apex+1,U

def deck(n,E,modules):
    L,B,R=map(set,modules)
    assert L.isdisjoint(R)
    p,=L&B;q,=R&B
    missing=lambda A: set(it.combinations(sorted(A),2))-E
    LM,RM,BM=missing(L),missing(R),missing(B)
    assert len(LM)==len(RM)==1 and len(BM)==2
    assert sum(len(set(e)) for e in BM)==len(set().union(*map(set,BM)))==4
    left=[{u} for u in sorted(L-set(next(iter(LM))))[:2]]
    right=[{u} for u in sorted(R-set(next(iter(RM))))[:2]]
    P=left+right
    local={u:sum(old_edge(u,v) in E for v in B if u!=v)-6 for u in B-{p,q}}
    assert sorted(local.values())==[1,1,2,2,2,2,2]
    for j in range(3):
       for middle in it.combinations(sorted(local),j):
          if sum(local[i] for i in middle)>2:continue
          for choices in it.product(range(5),repeat=j):
             if len({x for x in choices if x<4})<sum(x<4 for x in choices):continue
             G=[x.copy() for x in P]
             for x,v in zip(choices,middle):
                if x==4:G.append({v})
                else:G[x].add(v)
             m,F=raw_lift(n,E,G)
             yield m,F,G,middle,choices

if __name__=='__main__':
    import collections
    L={0,*range(9,17)};B=set(range(9));R={2,*range(17,25)}
    E=set().union(*(set(it.combinations(sorted(Z),2)) for Z in (L,B,R)))
    E-={(0,1),(2,3),(0,9),(2,17)}
    E|={(1,9),(3,17)}
    U=list(deck(25,E,(L,B,R)))
    C=collections.Counter()
    assert len(E)==106 and len(U)==57
    for n,G,A,S,tag in U:
       d=6*n-12-len(G)
       if any(i<4 for i in tag):assert d<0
       else:assert d>=0
       C[d]+=1
    assert dict(C)=={5:1,-1:28,3:7,-7:12,-3:8,1:1}
    print('short-chain group deck',len(U),'total;',sum(v for k,v in C.items() if k>=0),'pass Euler',dict(C))
