"""Check native twin-bank remounts and their colour architecture."""
from itertools import combinations
from functools import lru_cache
from pathlib import Path
import json
from rotation import rotation,e

def clique(U):return {e(a,b)for a,b in combinations(sorted(U),2)}
def core_colour(V,E,k):
    V=sorted(V);n=len(V)
    Adj=[sum(1<<j for j,u in enumerate(V)if u!=v and e(u,v)not in E)for v in V]
    @lru_cache(None)
    def independent(U):
        if not U:return ()
        b=U&-U;v=b.bit_length()-1;W=U^b
        return (b,)+tuple(b|a for a in independent(W&Adj[v]))+independent(W)
    f=(1<<n)-1;S=independent(f);mx=max(map(int.bit_count,S))
    T=[sorted((x for x in S if x>>v&1),key=int.bit_count,reverse=True)for v in range(n)]
    @lru_cache(None)
    def solvable(U,k):
        if U.bit_count()<=k:return True
        if U.bit_count()>k*mx:return False
        v=min((v for v in range(n)if U>>v&1),key=lambda v:(U&Adj[v]).bit_count())
        return any(solvable(U^a,k-1)for a in T[v]if a&U==a)
    return solvable(f,k)

for name,n,edge_count in [('short',21,99),('ore',22,105)]:
    G=json.loads(Path(__file__).with_name(name+'.json').read_bytes())
    p,q=G['twins'];A=set(range(10));B=set(range(10,n))-{p,q}
    E=[set(map(tuple,z))for z in G['pages']]
    assert len(E)==2 and not E[0]&E[1] and G['n']==n
    for Q,R,P in zip(E,G['rot'],G['pages'],strict=True):
        assert len(R)==n and len(Q)==len(P)
        rotation(R,Q)
    F=E[0]|E[1];assert len(F)==edge_count
    u0,u1=map(set,G['cover'])
    assert not u0&u1 and u0|u1==A
    L=[set(map(tuple,Q))for Q in G['left']]
    R=[set(map(tuple,Q))for Q in G['right']]
    assert all(set(f)<=A for P in L for f in P)
    assert all(set(f)<=B|{p,q}for P in R for f in P)
    for Q,l0,r0,U,t in zip(E,L,R,[u0,u1],[p,q],strict=True):
        assert Q==l0|r0|{e(t,x)for x in U}
    left=L[0]|L[1]
    K={u for u in A if all(u==v or e(u,v)in left for v in A)}
    C=A-K
    assert len(K)==5 and len(C)==5
    assert all(sum(e(u,v)in left for v in C-{u})==2 for u in C)
    # A simple 2-regular graph on five sites is a C5.
    assert left==clique(K)|{e(u,v)for u in K for v in C}|{e(u,v)for u,v in combinations(sorted(C),2)if e(u,v)in left}
    right=R[0]|R[1];body={e for e in right if set(e)<=B}
    assert right==body|{e(u,v)for u in B for v in (p,q)}
    assert not core_colour(B,body,6) and core_colour(B,body,7)
    assert any(clique(Q)<=F for Q in combinations(range(n),7))
    assert not any(clique(Q)<=F for Q in combinations(range(n),8))
    w=G['word'];assert len(w)==n and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in F)
    # The left bank is K5+C5, hence chi 8. The right needs 8, and in
    # any eight-coloured restriction the independent twins must agree.
    # If both banks use eight hues, their common right hue is absent
    # on the left, since their collective contacts cover all its sites.
    # Thus no proper 8-word; in a 9-word there cannot be two singleton
    # colours, since the only right-exclusive colour in this case is
    # the actual twice-occurring twin hue. If either bank uses all nine,
    # only the other bank's at-most-one missing hue can be a singleton.
    print(n,edge_count,list(map(len,E)),'chi 9, clique 7, at most one singleton')
