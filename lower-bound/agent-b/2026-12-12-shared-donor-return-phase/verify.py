"""Dependency-free literal premises and independently checked colouring and rotations."""
from itertools import combinations
from pathlib import Path
import json
def e(a,b):return tuple(sorted((a,b)))
def edges(G):
    F=set(map(tuple,G['edges']))
    assert len(F)==len(G['edges']) and all(0<=a<b<G['n'] for a,b in F)
    return F
def rotation(n,E,R):
    assert len(R)==n
    A={v:set()for v in range(n)}
    for a,b in E:A[a].add(b);A[b].add(a)
    assert all(len(R[v])==len(A[v]) and set(R[v])==A[v]for v in A)
    U=set(A)
    while U:
        v=min(U);C={v}; Q=[v]
        for u in Q:
            J=A[u]-C;C|=J;Q.extend(J)
        U-=C
        if len(C)==1:continue
        D={(a,b)for a in C for b in A[a]};m=len(D)//2;f=0
        while D:
            a,b=min(D);start=(a,b);f+=1
            while (a,b)in D:
                D.remove((a,b));a,b=b,R[b][R[b].index(a)-1]
            assert (a,b)==start
        assert len(C)-m+f==2
def layers(G):
    P,Q=map(lambda r:set(map(tuple,r)),G['pages'])
    assert not P&Q and P|Q==edges(G)
    for j,F in enumerate((P,Q)):rotation(G['n'],F,G['rot'][j])
    return len(P),len(Q)
def word(n,E,W,k):return len(W)==n and len(set(W))==k and all(W[u]!=W[v]for u,v in E)
def join_cycle(V,E,k,d):
    # K_k joined to bare cycle on d vertices.
    assert len(V)==k+d
    A={v:{w for w in V if e(v,w)in E}for v in V}
    K={v for v in V if len(A[v])==len(V)-1}; Z=set(V)-K
    assert len(K)==k and len(Z)==d and all(len(A[v]&Z)==2 for v in Z)
    seen={min(Z)};L=list(seen)
    for v in L:
        D=A[v]&Z-seen;seen|=D;L.extend(D)
    assert seen==Z
def cycles(S,F):
    out=set()
    def recur(L):
        if len(L)>=3 and e(L[-1],L[0])in F:
            out.add(frozenset(e(a,b)for a,b in zip(L,L[1:]+L[:1])))
        for v in sorted(S-set(L)):
            if v>L[0] and e(v,L[-1])in F:recur(L+[v])
    for x in S:recur([x])
    return out
def main():
    J=json.loads(Path(__file__).with_name('graphs.json').read_text())
    C,R,T=map(J.get,('cap','receiver','target'))
    F=edges(C);G=edges(R);H=edges(T)
    assert layers(C)==(30,28) and layers(R)==(63,64)
    assert word(12,F,C['word9'],9) and word(25,G,R['word9'],9)
    assert R['n']==25 and len(G)==127 and (T['n'],len(H))==(33,182)
    X=T['projection'];assert set(X)&set(range(25))==set(R['path'])
    assert len(X)==12 and len(set(X))==12 and len(F)==58
    FM={e(X[a],X[b])for a,b in F};assert FM|G==H
    B=set(R['path']);a,b,c,d=R['path'];assert [X[i]for i in C['path']]==[d,c,b,a]
    path={e(c,a),e(a,d),e(d,b)};gap={e(a,b),e(b,c),e(c,d)}
    assert G&FM==path and H&set(combinations(sorted(B),2))==path
    assert word(33,H,T['word10'],10)
    VC=set(C['path']);I=set(range(12))-VC
    join_cycle(I,F,3,5)
    assert all(e(i,j)in F for i in I for j in VC)
    RB,LB,RB2=map(set,R['covers']);assert RB==RB2 and RB&LB=={12}
    assert RB|LB==set(range(4,25))
    assert not (G&{e(u,v)for u in RB-{12}for v in LB-{12}})
    for (u,v),U in zip(((b,c),(a,b),(c,d)),(RB,LB,RB)):
        join_cycle(U,G,6,5)
        assert all(e(q,u)in G or e(q,v)in G for q in U)
        f={q if q!=v else u for q in U|{u,v}};assert len(f)==12
        z={e(u if s==v else s,u if t==v else t)for s,t in G if {s,t}<=U|{u,v}}
        assert len(z)==61 and all(s!=t for s,t in z)
    print('33/182: exact ten by the verified rank-nine covers and six-chromatic join, with a supplied ten-word')
    for P in J['split_rim_caps']:
        Z=edges(P); assert layers(P)==(33,33) and len(Z)==66 and P['n']==13
        assert word(13,Z,P['word9'],9)
        ports=set(P['path']); rim=set(range(3,7)); anchors={0,1,2}; tips=set(P['receiver'])
        assert anchors|rim|ports|tips==set(range(13)) and len(tips)==2
        assert set(combinations(sorted(anchors),2))<=Z
        assert all(e(i,j)in Z for i in anchors for j in rim|ports|tips)
        assert all(e(i,j)in Z for i in rim for j in ports)
        assert {f for f in Z if set(f)<=rim}=={(3,4),(4,5),(5,6)}
        assert e(*tips)in Z
        J=[{p for p in ports if e(t,p)in Z}for t in tips]
        assert J[0]==J[1] and len(J[0])==3
        assert all(any(e(t,u)in Z for u in h)for t in tips for h in ({3,5},{4,6}))
        a0,b0,c0,d0=P['path']
        M=dict(zip((a0,b0,c0,d0),(a,b,c,d)))
        M.update(zip(sorted(set(range(13))-set(M)),range(25,34)))
        FP={e(M[u],M[v])for u,v in edges(P)};assert FP&G==path
        assert len(FP|G)==190
    print('three 13/66 alternative caps and the corresponding 34/190 unions')
    w=12;S=B|{w}
    assert {v for v in B if e(v,w)in G}=={b,c}
    for v in (a,d):assert sum(e(v,u)in G for u in RB|LB)==2
    for z in set(X)-B:
        maps=lambda t:w if t==z else t
        HM={e(maps(u),maps(v))for u,v in H}; FC={e(maps(u),maps(v))for u,v in FM}
        assert len(HM)==180 and len({i for ed in HM for i in ed})==32
        assert FC|G==HM and FC&G==path|{e(w,b),e(w,c)}
        assert G&{e(u,v)for u in RB-{w}for v in LB-{w}}==set()
        SF={f for f in HM if set(f)<=S};assert SF==path|{e(w,v)for v in B}
        CY=cycles(S,SF); pairs={frozenset((p,q))for p,q in combinations(CY,2)if not p&q}
        left=frozenset({e(w,c),e(w,a),e(c,a)});right=frozenset({e(w,d),e(w,b),e(d,b)})
        assert pairs=={frozenset((left,right))}
        assert FM&{e(z,v)for v in B}=={e(z,v)for v in B}
    print('eight 32/180 true shared-anchor folds: separator-cycle ledger and degree premises verified')
if __name__=='__main__':main()
