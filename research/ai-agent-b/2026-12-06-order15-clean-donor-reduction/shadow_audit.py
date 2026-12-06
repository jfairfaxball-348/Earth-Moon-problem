"""Independent complete labelled 41-edge shadow budget replay."""
from collections import Counter
from itertools import combinations
from verify import F

def configs(G):
    # Old independence number two, so groups have size <=3 after one deletion.
    # Choose disjoint affordable groups in increasing order, independently of
    # any graph isomorphism or SAT split choice.
    out=[((),frozenset(),0)]
    for S,c in G:
        out.extend((q+(S,),U|S,r+c) for q,U,r in tuple(out) if not U&S and r+c<=2)
    return out

def check():
    hits=Counter()
    for b in (1,2,3):
        E=F(1,b)|{(u,v) for u in range(13) for v in (13,14)}|{(13,14)}
        assert len(E)==68
        A=set(range(15))
        for removed in sorted(E):
            P=E-{removed}
            N={u:{y if x==u else x for x,y in P if u in (x,y)} for u in A}
            G=[]
            for k in (1,2,3):
                for T in combinations(sorted(A),k):
                    if any(e in P for e in combinations(T,2)):continue
                    n=len(set().union(*(N[x] for x in T)))
                    c=n-k-5
                    assert c>=0
                    if c<=2:G.append((frozenset(T),c))
            C=[set(T) for T in combinations(sorted(A),8) if all(e in P for e in combinations(T,2))]
            for S,U,_ in configs(G):
                hits['labelled']+=1
                if any(len(T&U)<=1 for T in C):
                    hits['literal_old_clique']+=1
                else:
                    assert removed==(13,14)
                    assert len(S)<=1 and len(U)<=1
                    hits['contains_unshadowed_double_cone']+=1
    assert dict(hits)=={'labelled':3188,'literal_old_clique':3151,'contains_unshadowed_double_cone':37}
    print(dict(hits))
if __name__=='__main__':check()
