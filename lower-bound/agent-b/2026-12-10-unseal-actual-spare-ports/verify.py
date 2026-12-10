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

def words(entries,n,F,H,target):
    M=set()
    for old,w in entries:
        assert len(w)==n and set(w)<=set(range(9)) and all(w[a]!=w[b]for a,b in F)
        assert [w[u]for u in H]==list(range(8)) and tuple(old)==(w[3],w[15])
        M.add(tuple(old))
    assert M==target

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    P=pages(D['view']);F=set.union(*P)
    X=D['ports'];H=D['reference'];K=set(combinations(sorted(H),2))
    r={(a,b)for a,b in product((0,1,8),repeat=2)if a!=b}
    assert K<=F and (3,15)in F and all(E(x,u) in F for x in (3,15)for u in H[2:])
    words(D['witnesses'],40,F,H,r)
    expected={(h,f)for h in (0,1)for f in combinations(X,2)if f not in P[h]}
    assert P[0]&set(combinations(X,2))=={(0,1)}
    assert P[1]&set(combinations(X,2))=={(3,15)}
    seen=set()
    for w in D['sealed_cuts']:
        h=w['page'];f=tuple(w['add']);J={tuple(a)for a in w['subdivision']}
        assert f in J and J<=P[h]|{f}
        subdivision(J);seen.add((h,f))
    assert seen==expected
    for C in D['fifth_apertures']:
        G=pages(C);p=C['port'];a,b=C['term']
        assert p not in X and a in X and b in X and p not in (a,b)
        assert G[0]==P[0]|{(a,40),(p,40)}
        assert G[1]==P[1]|{(p,41),(b,41)}
        words(C['witnesses'],42,set.union(*G),H,r)
    A=D['exchange'];G=pages(A);Z=set.union(*G)
    assert G[0]==P[0] and G[1]==(P[1]-{(3,15)})|{(1,3)}
    assert Z==F-{(3,15)}|{(1,3)}
    words(A['modes'],40,Z,H,set(product((0,8),(0,1,8))))
    for t,C in enumerate(D['compressed'],1):
        Q=pages(C);L=set.union(*Q)
        K0=set(combinations(range(10),2))-{(a,b)for a in (0,1)for b in (2,3)}
        cross={(0,2),(1,3)} if t==2 else {(0,2)}
        assert L==K0|cross and len(L)==41+t
        assert set(combinations((0,1,*range(4,10)),2))<=L
        assert set(C['word8'])==set(range(8)) and all(C['word8'][a]!=C['word8'][b]for a,b in L)
        modes={(x,y)for x,y in product(range(3),repeat=2)
               if x!=y and x!=0 and (t==1 or y!=1)}
        observed=set()
        for m,w in C['modes']:
            assert len(w)==10 and all(w[a]!=w[b]for a,b in L)
            assert [w[u]for u in (4,5,6,7,8,9,0,1)]==list(range(8)) and set(w)<=set(range(9))
            assert tuple(m)==(w[2]-6,w[3]-6)
            observed.add(tuple(m))
        assert observed==modes
    print('Verified',len(seen),'Kuratowski cuts,',len(D['fifth_apertures']),
          'native old-label hinges, and all six colour modes of each chart.')
if __name__=='__main__':main()
