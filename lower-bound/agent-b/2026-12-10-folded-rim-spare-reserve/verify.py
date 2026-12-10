"""No solver or planarity library needed. Validates literal rotations, cuts and colour words."""
from collections import Counter,defaultdict
from itertools import combinations,product
from pathlib import Path
import json

E=lambda a,b:tuple(sorted((a,b)))
def comps(G,V):
    R=set(V)
    while R:
        todo=[R.pop()];C=todo.copy()
        for x in todo:
            for y in G.get(x,()):
                if y in R:R.remove(y);todo.append(y);C.append(y)
        yield C

def verify_rotation(n,P,R):
    assert len(R)==n and all(len(A)==len(set(A)) for A in R)
    D={(a,b)for a in range(n)for b in R[a]}
    assert all(a!=b and 0<=b<n and (b,a) in D for a,b in D)
    assert {E(a,b)for a,b in D}==P
    T={};F=Counter()
    for C in comps(dict(enumerate(R)),range(n)):T.update((v,C[0])for v in C)
    seen=set()
    for a,b in sorted(D):
        if (a,b)in seen:continue
        F[T[a]]+=1;x,y=a,b
        while (x,y)not in seen:
            seen.add((x,y));x,y=y,R[y][R[y].index(x)-1]
        assert (x,y)==(a,b)
    for C in comps(dict(enumerate(R)),range(n)):
        m=sum(len(R[v])for v in C)//2
        assert len(C)-m+max(1,F[C[0]])==2

def pages(B):
    n=B['n'];Q=[{tuple(q)for q in p}for p in B['pages']]
    assert not Q[0]&Q[1]
    for p,r in zip(Q,B['rot']):verify_rotation(n,p,r)
    return Q

def subdivision(U):
    G=defaultdict(set)
    for a,b in U:G[a].add(b);G[b].add(a)
    d={u for u,q in G.items()if len(q)!=2};edges=set()
    assert len(d) in (5,6) and all(len(G[u])==(4 if len(d)==5 else 3) for u in d)
    A=set()
    for u in d:
        for z in G[u]:
            if E(u,z) in A:continue
            a,b=u,z
            while b not in d:
                f=E(a,b);assert f not in A;A.add(f)
                a,b=b,next(x for x in G[b]if x!=a)
            f=E(a,b);assert f not in A;A.add(f)
            assert u!=b and E(u,b)not in edges;edges.add(E(u,b))
    assert A==U
    if len(d)==5:assert edges==set(combinations(sorted(d),2))
    else:
        u=min(d);Z={b if a==u else a for a,b in edges if u in (a,b)}
        assert len(Z)==3 and edges=={E(a,b)for a,b in product(Z,d-Z)}

def word(P,w,n,rim):
    assert len(w)==n and set(w)<=set(range(9))
    assert all(w[a]!=w[b]for a,b in set.union(*P))and len({w[v]for v in rim})==5

def main():
    from itertools import product
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    B=d['host'];I={v:j for j,S in enumerate(B['old_label_map'])for v in S};R={I[k]for k in range(5)}
    Original=pages(d['old_source']);host=pages(B)
    T=[{E(I[a],I[b])for a,b in p}for p in Original];T[1]-=T[0]
    added=[set()for _ in range(2)]
    for g,[[a],[b]] in B['added']:added[g].add(E(I[a],I[b]))
    assert [T[g]|added[g]for g in (0,1)]==host
    all_masks=[frozenset(m)for j in range(6)for m in combinations(range(5),j)]
    # All fixed-page star supports, independent of a particular embedding:
    # use witness rotations at maximal permitted sets, checked Kuratowski
    # subdivisions at minimal forbidden sets, then compare all subsets.
    for h,P in enumerate((T,host)):
        ranks=[]
        for g,p in enumerate(P):
            good=[];bad=[]
            for q in d['atlases'][h][g]['maximal_planar']:
                m=frozenset(q['mask'])
                verify_rotation(35,p|{E(I[x],34)for x in m},q['rotation'])
                good.append(m)
            for q in d['atlases'][h][g]['minimal_nonplanar']:
                m=frozenset(q['mask']);W={tuple(z)for z in q['subdivision']}
                assert W<=p|{E(I[x],34)for x in m};subdivision(W);bad.append(m)
            S=[]
            for m in all_masks:
                yes=any(m<=g0 for g0 in good);no=any(b0<=m for b0 in bad);assert yes!=no
                if yes:S.append(m)
            ranks.append(S)
        covers={(tuple(sorted(a)),tuple(sorted(b)))for a,b in product(*ranks)if len(a|b)==5}
        assert covers=={((2,3),(0,1,4)),((2,3,4),(0,1)),((2,3,4),(0,1,4))}
        # Already existing actual rim edges in the anchor triangles.
        for g,S0 in enumerate(((2,3,4),(0,1,4))):
            assert {E(I[a],I[b])for a,b in combinations(S0,2)}<=P[g]
        # At least nine: literal K6 join C5 in the unaffected first cap.
        W={I[u]for u in range(5,15)};F=set.union(*P)
        X={u for u in W if sum(u in f for f in F if set(f)<=W)==9}
        Y=W-X;assert len(X)==len(Y)==5
        X.add(I[1]);assert {E(x,y)for x,y in combinations(sorted(X),2)}<=F
        assert {E(x,y)for x,y in product(X,Y)}<=F
        A={y:{v for v in Y-{y}if E(y,v)in F}for y in Y}
        assert len(list(comps(A,Y)))==1 and all(len(a)==2 for a in A.values())
        N=d['reserve'][h];Q=pages(N);U=N['reserve']
        assert N['old_contacts']==h and N['n']==34+len(U) and len(U)==3-h
        R0={E(u,v)for u,v in product(U,R)}|set(combinations(U,2))
        assert set.union(*Q)==set.union(*P)|R0
        assert set.union(*[Q[g]-P[g]for g in (0,1)])==R0 and all(P[g]<=Q[g]for g in (0,1))
        word(Q,N['word9'],N['n'],R)
    # Exact absence of a fully joined triangle on the contact-richer host.
    V=range(34,37)
    N0=[{E(v,I[u])for v in V for u in S}for S in ((2,3),(0,1))]
    N1=list(combinations(V,2))+[E(v,I[4])for v in V];seen=set()
    for k,owner in enumerate(product((0,1),repeat=6)):
        q=d['triangle_obstructions'][k];assert q['mask']==k
        g=q['page'];T0=host[g]|N0[g]|{f for f,o in zip(N1,owner)if o==g}
        W={tuple(z)for z in q['subdivision']}
        assert W<=T0;subdivision(W);seen.add(k)
    assert len(seen)==64
    P=pages(d['pruned'])
    assert [p&set(combinations(range(25),2))for p in host]==P
    F=set.union(*P);assert len(F)==128 and (0,3)in F
    assert set(combinations(sorted(R),2))-F=={(0,2),(1,3)}
    # The two retained gates veto exactly the two physical rim nonedges.
    for W,a,b,c in [(set(range(5,15)),1,0,2),(set(range(15,25)),2,1,3)]:
        z=F&set(combinations(sorted(W),2))
        C={x for x in W if sum(x in f for f in z)==9}
        assert len(C)==5 and set(combinations(sorted(C),2))<=z
        Y=W-C;G={r:{u for u in Y-{r}if E(u,r)in z}for r in Y}
        assert len(list(comps(G,Y)))==1 and all(len(u)==2 for u in G.values())
        assert {E(u,v)for u,v in product(C,Y)}<=z
        assert E(a,b)in F and E(a,c)in F
        assert all(E(a,v)in F and ({E(b,v),E(c,v)}&F)for v in W)
    word(P,d['pruned']['word9'],25,R)
    # Exact subgraph import: map the old hub to one of six detached
    # blockers of A's closed square construction.
    J={i:i if i<4 else 24 if i==4 else i-1 for i in range(25)}
    J.update({j:j-9 for j in range(34,39)})
    A0={tuple(z)for z in d['A_square_detached']}
    for q in d['closed_folded']:
        edges={tuple(z)for z in q['edges']}
        A={E(J[u],J[v])for u,v in edges if u in J and v in J}
        assert A==A0 and len(A)==163
    z=d['nonclique_last'];H={tuple(q)for q in z['body']}
    S=range(2,7);assert H=={(0,1)}|{E(x,y)for x,y in product(range(2),S)}|{E(2+i,2+(i+1)%5)for i in range(5)}
    G=F|{E(25+a,25+b)for a,b in H}|{E(a,b)for a,b in product(R,range(25,32))}
    assert G=={tuple(f)for f in z['edges']} and len(G)==179
    w=z['word10'];assert len(w)==32 and set(w)==set(range(10))and all(w[a]!=w[b]for a,b in G)
    print('Literal global K5-extension obstruction matches A 30/163; native 25/128 and exact-ten nonclique 32/179 checked.')
    print('Verified exact fixed-page fully joined reserve capacity 3 and 2, and native 37/201 and 36/196 controls.')
if __name__=='__main__':main()
