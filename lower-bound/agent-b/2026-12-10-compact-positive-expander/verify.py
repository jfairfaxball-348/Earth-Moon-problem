"""Standard-library replay for physical guard-edge palette relays."""
import json
from pathlib import Path

def e(a,b):
    return tuple(sorted((a,b)))

def rotation(R,E):
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert len(D)==sum(map(len,R))
    assert all(0<=v<len(R) and u!=v and (v,u) in D for u,v in D)
    assert {e(u,v) for u,v in D}==E
    left=set(range(len(R)))
    while left:
        u=min(left);Q=[u];V={u}
        for u in Q:
            for v in R[u]:
                if v not in V:
                    V.add(v);Q.append(v)
        left-=V;arcs={(u,v) for u in V for v in R[u]}
        m=len(arcs)//2;f=int(not arcs)
        while arcs:
            initial=u,v=min(arcs)
            while (u,v) in arcs:
                arcs.remove((u,v))
                u,v=v,R[v][(R[v].index(u)+1)%len(R[v])]
            assert (u,v)==initial
            f+=1
        assert len(V)-m+f==2

from itertools import combinations
Z=json.loads(Path(__file__).with_name('certificate.json').read_text())
def P(D):
    Q=[set(map(tuple,p))for p in D['pages']]
    assert not Q[0]&Q[1]
    return Q
def cert(D,R='rot'):
    A=P(D)
    for p,r in zip(A,D[R]):
        assert D['n']==len(r)
        rotation(r,p)
    return A
def K(V):return set(combinations(sorted(V),2))
def m0(w):return {int(k):v for k,v in w.items()}
def mask(T,w):return sum((w[u]==w[v])<<i for i,(u,v) in enumerate(T))
def proper(n,E,w):
    return len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in E)

F,S,C=Z['full'],Z['relay'],Z['starter']
B=cert(F);Q=cert(S);R=cert(C,'rotations')
assert (F['n'],S['n'],C['n'])==(12,11,10)
assert F['ports']==[[0,1],[2,3],[0,10],[11,1]]
O=F['source'];origin=P(O)
assert O['n']==10 and O['ports']==F['ports'][:2]
assert set.union(*origin)==K(range(10))-{tuple(f)for f in O['ports']}
def split(u,h):return u if u not in (0,1)or u==h else u+10
def fold(u):return u if u<10 else 0 if u==10 else 10
for h in (0,1):
    assert B[h]=={e(split(u,h),split(v,h))for u,v in origin[h]}
    assert Q[h]=={e(fold(u),fold(v))for u,v in B[h]}
assert S['ports']==[[fold(u)for u in p]for p in [*F['ports'][:2],F['ports'][3]]]
for graph,phases,words,allowed in [
    (F,B,Z['full']['words'],set(range(16))-{12}),
    (S,Q,Z['relay']['words'],set(range(8))-{4}),
    (C,R,Z['starter_words'],set(range(1,8))),
]:
    assert set(map(int,words))==allowed
    for a,w in words.items():
        assert proper(graph['n'],set.union(*phases),w) and mask(graph['ports'],w)==int(a)
assert set.union(*R)==K(range(10))-{tuple(x)for x in C['ports']}
assert all(len({u for e in Q[h]for u in e}&set(S['ports'][2]))==1 for h in (0,1))
# F, S: all equalities on the aliases allow reading the original ten
# colours. If x,y both differ, the original K10 minus matching would
# have ten distinct hues. C: same proof with three comparisons.

for D in Z['controls']:
    X=cert(D); M=list(map(m0,D['maps']));n=D['n']
    W=[p.copy()for p in R];ports=[list(p)for p in C['ports']]
    used=set(range(10))
    for J in M:
        assert set(J)==set(range(11)) and set(J.values())&used==set(ports[-1])
        assert len(set(J.values()))==11
        assert [J[u]for u in S['ports'][2]]==ports[-1]
        used|=set(J.values())
        for h in (0,1):
            W[h]|={e(J[u],J[v])for u,v in Q[h]}
        ports=ports[:-1]+[[J[u]for u in p]for p in S['ports'][:2]]
    assert W==X and used==set(range(n)) and ports==D['ports']
    assert n==10+9*len(M) and len(set.union(*X))==42+43*len(M)
    a=len(ports);assert a==3+len(M)
    assert all(len({u for f in X[h]for u in f}&set(ports[0]))==1 for h in (0,1))
    assert proper(n,set.union(*X),D['word'])
    for target in range(1,1<<a):
        U=target;records=[]
        for i in range(len(M)):
            s=a-i-2
            pair=U>>s;before=U&((1<<s)-1)
            alpha=int(not before)
            assert pair or not alpha
            records.append(pair|(alpha<<2));U=before|(alpha<<s)
        word=dict(enumerate(Z['starter_words'][str(U)]))
        for J,k in zip(M,records[::-1]):
            w=S['words'][str(k)]
            pr={w[u]:word[v]for u,v in J.items()if v in word}
            assert len(pr)==len(set(pr.values()))
            pr.update(zip(sorted(set(range(9))-pr.keys()),sorted(set(range(9))-set(pr.values()))))
            for u,v in J.items():
                assert word.setdefault(v,pr[w[u]])==pr[w[u]]
        assert proper(n,set.union(*X),[word[u]for u in range(n)]) and mask(ports,word)==target
    print('OR',a,n,list(map(len,X)),(1<<a)-1,'proper nine modes')

for D in json.loads(Path(__file__).with_name('signed-controls.json').read_text()):
    P1=cert(D); T=list(map(m0,D['maps'])); L=[list(p)for p in C['ports']]
    E=[];K0=[p.copy()for p in R];seen=set(range(10))
    for J in T:
        assert set(J)==set(range(12)) and len(set(J.values()))==12
        assert set(J.values())&seen==set(L[-1])
        assert [J[u]for u in F['ports'][2]]==L[-1]
        seen.update(J.values())
        for h in (0,1):
            K0[h]|={e(J[u],J[v])for u,v in B[h]}
        L=L[:-1]+[[J[u]for u in p]for p in F['ports'][:2]]
        if D['expand_x']:
            L[-2:]=L[-2:][::-1]
        E.append([J[u]for u in F['ports'][3]])
    assert L==D['positive'] and E==D['negative'] and K0==P1 and seen==set(range(D['n']))
    a,b=len(L),len(E)
    assert len(set(sum([L[0],*E],[])))==2+2*b
    for h in (0,1):
        U={u for f in P1[h]for u in f}
        assert all(len(U&set(f))==1 for f in [L[0],*E])
    assert proper(D['n'],set.union(*P1),D['word'])
    count=0
    for z in range(1<<(a+b)):
        target=z&((1<<a)-1);negative=z>>a
        if not target and negative==(1<<b)-1:
            continue
        q=target;record=[]
        for i in range(b,0,-1):
            s=i+1;outs=q>>s;before=q&((1<<s)-1)
            if D['expand_x']:
                outs=((outs&1)<<1)|(outs>>1)
            v=negative>>(i-1)&1
            alpha=int(bool(outs)or not v)
            record.append(outs|(alpha<<2)|(v<<3));q=before|(alpha<<s)
        painted=dict(enumerate(Z['starter_words'][str(q)]))
        for J,k in zip(T,record[::-1]):
            w=F['words'][str(k)]
            pr={w[u]:painted[v]for u,v in J.items()if v in painted}
            assert len(pr)==len(set(pr.values()))
            pr.update(zip(sorted(set(range(9))-pr.keys()),sorted(set(range(9))-set(pr.values()))))
            for u,v in J.items():
                assert painted.setdefault(v,pr[w[u]])==pr[w[u]]
        assert proper(D['n'],set.union(*P1),[painted[u]for u in range(D['n'])])
        assert mask(L+E,painted)==z
        count+=1
    assert count==D['count']==(1<<(a+b))-1
    print('signed',D['n'],list(map(len,P1)),a,b,count,'exact masks')
