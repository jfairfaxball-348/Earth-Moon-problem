"""Standard-library replay of the two-cross relay and its actual fold."""
import json,itertools as I
from pathlib import Path
from rotation_replay import verify_pages, edge

def can_colour(n,F,L,flags,k=9):
    key=list(range(n))
    for bit,(a,b) in zip(flags,L,strict=True):
        if bit:
            x,y=key[a],key[b]
            key=[x if z==y else z for z in key]
    F=set(F)|{q for bit,q in zip(flags,L,strict=True)if not bit}
    if any(key[a]==key[b] for a,b in F):return False
    V=sorted(set(key));N={u:set()for u in V}
    for a,b in F:
        a,b=key[a],key[b];N[a].add(b);N[b].add(a)
    # Pin a maximal clique by colour permutation; growing it greedily is safe.
    C=[]
    P=set(V)
    while P:
        u=max(P,key=lambda v:(len(P&N[v]),len(N[v]),-v))
        C.append(u);P&=N[u]
    if len(C)>k:return False
    w={u:c for c,u in enumerate(C)}
    def visit(R,used):
        if not R:return True
        rows=[]
        for u in R:
            T={w[v]for v in N[u]if v in w}
            if len(T)==k:return False
            rows.append((len(T),len(N[u]&R),len(N[u]),u,T))
        _,_,_,u,T=max(rows)
        for c in range(min(used+1,k)):
            if c in T:continue
            w[u]=c
            if visit(R-{u},max(used,c+1)):return True
            del w[u]
        return False
    return visit(set(V)-w.keys(),len(w))

def check_modes(n,F,L,S):
    for f,w in S.items():
        assert len(w)==n and min(w)>=0 and max(w)<9
        assert all(w[a]!=w[b] for a,b in F)
        assert f==tuple(int(w[a]==w[b]) for a,b in L)
    for f in I.product((0,1),repeat=3):
        assert can_colour(n,F,L,f)==(f in S), f

def words(J):
    return {tuple(s['flags']):s['word9'] for s in J['states']}

here=Path(__file__).resolve().parent
d=json.loads((here/'graphs.json').read_text())
O=d['original'];A=d['cross'];B=d['fold']
L=[tuple(O[c]) for c in ('heads','cut1','cut2')]
P=verify_pages(O);F=P[0]|P[1]
assert O['n']==23 and len(F)==121
check_modes(23,F,L,words(O))
P1=verify_pages(A);H=P1[0]|P1[1]
assert A['n']==23 and len(H)==123 and H-F=={(3,19),(13,21)} and not F-H
assert all(e[0] not in O['tail'] and e[1] in O['tail'] for e in H-F)
assert len(set.union(*(set(e) for e in H-F)))==4
check_modes(23,H,L,words(A))
a,b=B['fold'];assert (a,b)==(8,18) and (a,b)not in F
M={j:j if j<b else a if j==b else j-1 for j in range(23)}
J=set.union(*verify_pages(B))
assert B['n']==22 and len(J)==114 and J=={edge(M[u],M[v])for u,v in F}
L1=[edge(M[u],M[v])for u,v in L]
check_modes(22,J,L1,{tuple(map(int,k)):w for k,w in B['flag_words'].items()})
assert set(words(A))=={(0,0,0),(0,0,1),(0,1,1),(1,1,1)}
assert set(B['flag_words'])=={'000','001'}
print('23/123 two-cross relay preserves all four modes; 22/114 fold has exactly 000 and 001')
