import itertools as it

def edge(a,b):return tuple(sorted((a,b)))

def mk(groups):
    old=set(it.combinations(range(9),2))-{(0,1)}
    V={v for S in groups for v in S};A=old.copy();z=9+len(groups)
    for i,S in enumerate(groups):
        assert not any((u,v) in old for u,v in it.combinations(sorted(S),2))
        for v in range(9):
            if any(tuple(sorted((v,u))) in old for u in S):A.add((v,9+i))
    A.update((v,z) for v in range(z) if v not in V)
    return z+1,A
FAMILIES={'A-two-interior':[[2],[3]],'B-separate-endpoints':[[2],[0],[1]],'C-shared-endpoint-shadow':[[2],[0,1]],'D-two-interior-shared-endpoints':[[2],[3],[0,1]]}


def permits(n,E,I,C):
    Z=sorted(I);A=[set() for _ in range(n)]
    for u,v in E:A[u].add(v);A[v].add(u)
    top=max(abs(x) for a in C for x in a);pairs=[]
    for a,b in it.combinations(range(n),2):
       if A[a]-{b}!=A[b]-{a}:continue
       p=list(range(n));p[a],p[b]=p[b],p[a]
       assert {edge(p[u],p[v]) for u,v in Z}==set(Z)
       W=[(I[u,v],I[edge(p[u],p[v])]) for u,v in Z if (u,v)!=edge(p[u],p[v])]
       if not W:continue
       top+=1;prev=top;C.append([prev])
       for x,y in W:
          C.append([-prev,x,-y]) # at first difference keep lexicographically larger
          top+=1;q=top
          C.extend([[-q,prev],[-q,-x,y],[-q,x,-y],[-prev,x,y,q],[-prev,-x,-y,q]])
          prev=q
       pairs.append((a,b))
    return pairs

