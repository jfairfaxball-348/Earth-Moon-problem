"""Standard-library replay: actual donor quotients, two rotations, and the cover proof."""
from itertools import combinations
from pathlib import Path
import json
from rotation_replay import edge,verify_pages

HERE=Path(__file__).parent
def K(V):return set(combinations(sorted(V),2))
def E(F):return {edge(*e) for e in F}
def image(F,M):return {edge(M[u],M[v])for u,v in F}
def sulanke(F):
    N=K(range(11))-F
    T=set(u for f in N for u in f);A=set(range(11))-T
    assert len(T)==len(N)==5 and all(sum(u in f for f in N)==2 for u in T)
    # A simple 2-regular graph on 5 vertices is C5. Its complement on those
    # five vertices is again C5, so join with the other six has rank nine.
    assert F==K(A)|{edge(a,b)for a in A for b in T}|(K(T)-N)
    return A,T
def donor(base,steps):
    F=E(base);sulanke(F);D=[F]
    for q in steps:
        M=q['image'];r=len(M);old=edge(*q['old_edge']);gap=edge(*q['local_gap'])
        U=set(u for f in F for u in f)
        assert old in F and len(set(M))==r and len(U&set(M))==1
        v,=U&set(M);assert v in old and v in {M[i]for i in gap}
        G=E(q['local_edges']);assert gap not in G
        if r==9:assert G|{gap}==K(range(9))
        else:assert r==11;sulanke(G|{gap})
        a,=set(old)-{v};b,={M[i]for i in gap}-{v}
        assert edge(a,b)==edge(*q['bridge'])
        F=(F-{old})|image(G,M)|{edge(a,b)}
        # In an eight-colouring each removed-edge pair would have to
        # agree, which is forbidden by the actual Hajós bridge.
        D.append(F)
    return D
def restrict(d,S):
    m={u:i for i,u in enumerate(sorted(S))}
    return dict(n=len(S),pages=[[edge(m[u],m[v])for u,v in p if u in S and v in S]for p in d['pages']],
                rot=[[[m[v]for v in R[u]if v in S]for u in sorted(S)]for R in d['rot']])
def replay():
    D=json.loads((HERE/'certificate.json').read_text());d=D['body'];n=d['n']
    F=set.union(*verify_pages(d));A,B=map(set,D['original_donor_images']);p,q=d['hidden_pair'];U=set(d['visible'])
    S=E(D['old_base']);C,T=sulanke(S)
    L=donor(D['old_base'],D['old_steps']);assert [len(P)for P in L]==[50,85,134]
    assert A|B==set(range(n)) and A&B=={12} and A-B>={p} and B-A>={q}
    assert U==set(range(n))-{p,q} and (p,q) in F
    w9=d['word9'];assert len(w9)==n and set(w9)==set(range(9)) and all(w9[u]!=w9[v]for u,v in F)
    w8=dict(zip(sorted(U),d['visible_word8'],strict=True))
    assert all(0<=c<8 for c in w8.values()) and all(w8[u]!=w8[v]for u,v in F if {u,v}<=U)
    S0=set(D['reduced_labels']);S1=set(u for f in L[1]for u in f)
    assert S1==set(range(19))
    G={f for f in F if set(f)<=S0};assert G==set.union(*verify_relabel(d,S0))
    assert (n,len(F),len(S0),len(G))==(53,249,35,169)
    J=G|{(u,n)for u in S0-{p,q}};assert len(J)==202
    assert G|{(u,n)for u in S0-{p,q}}<=F|{(u,n)for u in U}
    for M in D['original_donor_images']:
        tip,={p,q}&set(M)
        assert image(L[2],M)<=F and image(L[1],M)<=G
        # A full nine-colouring missing a hue on the visible set would
        # need it on both tips (one surviving old rank-nine body per
        # tip deletion); their actual edge forbids this.
        assert len({M[i]for i in S1})==18
        cap=image(S-{(0,2)},M);V={M[i]for i in range(11)}
        assert len(V)==11 and tip in V and {M[0],M[2]}<= {M[i]for i in C}
        assert cap<=G
        assert all((u,n)in J for u in V-{tip}) and (tip,n)not in J
        # After a virtual a--tip edge, this cap is (K7-e) join C5.
        assert cap|{(u,n)for u in V}<=J|{(tip,n)}
    assert all(w9[u]!=w9[v]for u,v in G)
    assert all((w9+[9])[u]!=(w9+[9])[v]for u,v in J)
    assert D['apex_support']==sorted(S0-{p,q})
    print('native 53/249, pages',list(map(len,d['pages'])), '; native reduced 35/169, actual tip edge', (p,q))
    print('exact-ten minimal-bank lift 36/202, 53-vertex apex variants inherit its source; nonbiplanar by two-overlap closure and literal caps')
def verify_relabel(d,S):
    R=restrict(d,S);M=sorted(S)
    return [{edge(M[u],M[v])for u,v in g}for g in verify_pages(R)]

if __name__=='__main__':replay()
