"""Replay actual overlap and colour/obstruction data, with no SAT dependency."""
from itertools import combinations,product
from pathlib import Path
import json
def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(combinations(sorted(V),2))
def E(L):return set(map(tuple,L))
def clique_number(U,F):
    N={u:{v for v in U-{u}if e(u,v)in F}for u in U}
    best=0
    def go(W,k):
        nonlocal best
        best=max(best,k)
        while len(W)+k>best:
            u=min(W);W=W-{u};go(W&N[u],k+1)
    go(set(U),0)
    return best
def col(U,F,m):
    N={u:{v for v in U-{u}if e(u,v)in F}for u in U};C={}
    def f():
        if len(C)==len(U):return True
        a=max(U-C.keys(),key=lambda u:(len({C[v]for v in N[u]if v in C}),len(N[u]),-u))
        bad={C[v]for v in N[a]if v in C}
        for i in range(min(m,len(set(C.values()))+1)):
            if i in bad:continue
            C[a]=i
            if f():return True
            del C[a]
        return False
    return f()
def word(n,F,w):
    assert len(w)==n and set(w)==set(range(10)) and all(w[a]!=w[b]for a,b in F)
def body(U,F):
    Q={u for u in U if all(e(u,w)in F for w in U-{u})};S=U-Q
    assert len(Q)==len(S)==5 and all(sum(e(v,u)in F for u in S-{v})==2 for v in S)
    assert clique_number(U,F)==7
    return Q
def main():
    D=json.loads((Path(__file__).parent/'certificate.json').read_text())
    A=D['original'];alias={int(k):v for k,v in A['alias'].items()};P=A['cap']
    old=E(sum(A['base'],[]));raw=E(A['edges']);F={e(alias[a],alias[b])for a,b in P['F']}
    assert raw==old|F and len(raw)==202 and A['n']==36
    word(36,raw,A['word10'])
    U=set(range(5,15));V=set(range(15,25));Q=body(U,old);body(V,old)
    assert all(e(u,2)in old and (e(u,1)in old or e(u,3)in old)for u in U)
    assert all(e(v,4)in old and (e(v,0)in old or e(v,3)in old)for v in V)
    assert {(0,1),(1,2),(2,3),(0,4),(3,4)}<=old
    G=set(P['G']);W=set(P['W']);Z=set(range(4,15))-G
    trim={e(alias[2],alias[v])for v in G-W};cap=F-trim;target=old|cap
    assert len(target)==198
    s={alias[v]for v in Z};J={alias[v]for v in range(4,15)}
    assert len(s)==3 and all(e(v,u)in cap for v,u in product(J,[1,3]))
    H=J|{0};assert not col(H,cap,7) and col(H,cap,8)
    Q7=[set(c)for c in combinations(sorted(J),7)if K(c)<=cap]
    assert Q7 and all(s<=c for c in Q7)
    # Literal nine-clique in quotient of the old body, disjoint interiors.
    t=99
    oldU=old&K(U|{1,2,3})
    quo={e(t if a in {1,3}else a,t if b in {1,3}else b)for a,b in oldU}
    assert clique_number(U|{2,t},quo)==9
    for d in D['folds']:
        x,y=d['merged_old'],d['merged_cap']
        assert x in Q and y in s and e(x,y)not in target
        assert all(x in B for B in combinations(sorted(U),7)if K(B)<=old)
        f=lambda a:x if a==y else a-int(a>y)
        L={e(f(a),f(b))for a,b in target}
        assert L==E(d['edges']) and len(L)==197 and d['n']==35
        assert not any(a==b for a,b in L) and clique_number(set(range(35)),L)<=8
        word(35,L,d['word10'])
        R=U-{x}|{2,t}
        assert clique_number(R,quo)==8
    print('Verified two real 35/197 exact-ten targets and the old 36/202 quotient obstruction.')
if __name__=='__main__':main()
