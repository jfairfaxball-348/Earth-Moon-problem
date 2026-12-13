"""Verify the actual Ore rule and the absence of the old cap, without networkx or SAT."""
from pathlib import Path
from itertools import combinations
from rotation_replay import edge,verify_pages
import json
HERE=Path(__file__).parent
def E(F):return {edge(*e)for e in F}
def pair(k):return set(combinations(sorted(k),2))
def word(d,E):
    w=d['word9'];assert len(w)==d['n'] and set(w)==set(range(9))
    assert all(w[u]!=w[v]for u,v in E)
def cliques(A,V,r):
    if not r:yield ();return
    V=set(V)
    while len(V)>=r:
        u=min(V);V.remove(u)
        yield from ((u,)+w for w in cliques(A,V&A[u],r-1))
def near_cap(A):
    V=set(range(len(A)))
    # Any K6 minus at most one edge contains a 5-clique.
    for K in cliques(A,V,5):
        I=set(K)
        for v in V-I:
            if len(A[v]&I)<4:continue
            W=set.intersection(*(A[u]for u in K+(v,)))
            if len(W)<5:continue
            for R in combinations(sorted(W),5):
                # In a K8-free graph a C5 in this common neighbourhood
                # must be chordless; a chord gives a triangle with this K5.
                if all(len(A[u]&set(R))==2 for u in R):return K+(v,),R
    return None
def test_no_cap(n,E):
    A=[set()for v in range(n)]
    for u,v in E:A[u].add(v);A[v].add(u)
    assert next(cliques(A,set(range(n)),8),None) is None
    assert near_cap(A) is None
def check_weld(left,right,d):
    P=verify_pages(d)
    A=set.union(*left);B=set.union(*right);gap=edge(*d['old_gap']);assert gap in A
    t=d['split'];n=max(v for f in A for v in f)+1
    m=max(v for f in B for v in f)+1
    M,N=map(list,d['maps'])
    assert len(M)==len(N)==m and len(set(M))==len(set(N))==m
    assert M[t]!=N[t] and set(gap)=={M[t],N[t]}
    assert all(M[x]==N[x] for x in range(m) if x!=t)
    assert set(M)-{M[t]}==set(N)-{N[t]}==set(range(n,n+m-1))
    assert d['n']==n+m-1
    assert P==[(Q-{gap})|{edge(L[a],L[b])for a,b in R}for Q,R,L in zip(left,right,(M,N),strict=True)]
    assert len(set.union(*P))==len(A)+len(B)-1
    # Any proper eight-word on the union makes the ends of gap equal,
    # or it eight-colours the left source. Equal ends pull back through
    # both literal split maps to an impossible eight-word of the right.
    word(d,set.union(*P))
    return P
def crossed_returns(n,F):
    # The concrete eight-edge wheel that transfers the two incompatible
    # locking constraints. The rim diagonals are both absent.
    u,v,b,c,z=1,11,10,15,12; a=n
    cap_core={0,1,4,5,6,7}; rim=[2,3,11,9,8]
    cap_rim=set(rim);old=cap_core|cap_rim
    restore=edge(u,v);other=edge(b,c)
    partial=(pair(cap_core)-{(0,1)})|{edge(i,j)for i in cap_core for j in rim}
    partial|={edge(rim[i],rim[(i+1)%5])for i in range(5)}
    assert restore in partial and other not in partial
    assert partial-{restore}<=F and restore not in F
    # A two-colour route for the missing edge with internal labels
    # outside the restored cap is forbidden.
    assert {b,c,z}.isdisjoint(old)
    clique={b,c,11,12,13,14,16,17}
    assert u not in clique and other not in F and pair(clique)-{other}<=F
    # All apex spokes are explicit in the lift, so restoring other
    # anywhere outside its seven retained old sites gives a literal K9.
    H={edge(i,j)for i in (u,v)for j in (b,c)}
    H|={edge(z,i)for i in (u,v,b,c)}
    assert H<=F and len(H)==8
    assert len(old|clique)==18 and set(range(18))==old|clique
    # Directly exhaust the 256 page words of this eight-edge proof:
    # u-b-c comparison is via b--u--c, while u--v uses a private
    # route with interiors among b,c,z only.
    X=sorted(H)
    for mask in range(1<<len(X)):
        Q=[{f for i,f in enumerate(X)if bool(mask>>i&1)==bool(h)}for h in (0,1)]
        if any({edge(b,u),edge(u,c)}<=p for p in Q):continue
        found=False
        for p in Q:
            seen={u};todo=[u]
            for y in todo:
                for k in (u,v,b,c,z):
                    if k not in seen and edge(y,k)in p:seen.add(k);todo.append(k)
            found|=v in seen
        assert found

def check_base(d,E0):
    F=E(d['old_base']);U=set(range(11));T=pair(U)-F;Z=set(u for e in T for u in e)
    assert len(T)==len(Z)==5 and all(sum(u in e for e in T)==2 for u in Z)
    # Sulanke graph is K6+C5 and therefore needs nine colours.
    j=d['first_join'];M=j['image'];B=E(j['local_edges']);gap=edge(*j['local_gap'])
    assert gap not in B and B|{gap}==pair(range(9))
    cut=edge(*j['old_edge']);assert cut in F
    a,=U&set(M);assert a in cut and a in {M[u]for u in gap}
    b,=set(cut)-{a};c,={M[v]for v in gap}-{a}
    assert edge(b,c)==edge(*j['bridge'])
    J=(F-{cut})|{edge(M[u],M[v])for u,v in B}|{edge(b,c)}
    assert len(J)==85 and U|set(M)==set(range(19))
    # An 8-word on the Hajós union makes both deleted edge pairs
    # equal, contradicting the retained bridge. Then pull back along
    # the loopless image to obtain the same lower bound for E0.
    N=d['map'];assert len(N)==19 and set(N)==set(range(18))
    assert {edge(N[u],N[v])for u,v in J}==E0

def main():
    d=json.loads((HERE/'certificate.json').read_text())
    X=d['base18'];P=verify_pages(X);word(X,set.union(*P));assert (X['n'],len(set.union(*P)))==(18,84)
    check_base(d['base_rank_proof'],set.union(*P))
    W=d['middle35'];A=[E(q)for q in W['left_pages']];B=[E(q)for q in W['source_pages']]
    assert not A[0]&A[1] and not B[0]&B[1] and set.union(*A)==set.union(*B)==set.union(*P)
    Q=check_weld(A,B,W);assert (W['n'],sum(map(len,Q)))==(35,167)
    for a in d['native69']:
        V=check_weld(Q,Q,a);F=set.union(*V)
        assert (a['n'],len(F))==(69,333);test_no_cap(a['n'],F)
        w=a['word9']+[9];G=F|{(v,a['n'])for v in range(a['n'])}
        assert len(G)==402 and all(w[u]!=w[v]for u,v in G)
        assert all((u,a['n']) in G for u in range(18))
        crossed_returns(a['n'],F)
        print('native 69/333',list(map(len,V)),'gap',a['old_gap'],'split',a['split'],'no K8 or cap; exact-ten 70/402 lift not biplanar')
if __name__=='__main__':main()
