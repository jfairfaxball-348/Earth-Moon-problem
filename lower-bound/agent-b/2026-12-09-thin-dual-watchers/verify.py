"""Replay the compact two-selector guard and named residual lists."""
import itertools as I
from collections import Counter
import json
from pathlib import Path

J=json.loads(Path(__file__).with_name('certificate.json').read_text())
def edge(u,v):return tuple(sorted((u,v)))
def clique(V):return {edge(u,v)for u,v in I.combinations(V,2)}
def pages(q):
    P=[set(map(tuple,p))for p in q['pages']]
    assert not P[0]&P[1]
    assert all(a<b for p in P for a,b in p)
    return P
def valid(w,E,k):
    return all(0<=w[u]<k and 0<=w[v]<k and w[u]!=w[v]for u,v in E)
def sphere(R,E):
    T={(u,v)for u,row in enumerate(R)for v in row}
    assert len(T)==sum(map(len,R)) and all(u!=v and (v,u)in T for u,v in T)
    assert {edge(u,v)for u,v in T}==E
    U=set(range(len(R)))
    while U:
        u=min(U);S={u};W=[u]
        for u in W:
            for v in R[u]:
                if v not in S:S.add(v);W.append(v)
        U-=S
        D0={(u,v)for u,v in T if u in S}
        m=len(D0)//2;f=int(not D0)
        while D0:
            t=a,b=min(D0)
            while (a,b)in D0:
                D0.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
            assert (a,b)==t;f+=1
        assert len(S)-m+f==2
def M(o):return {int(u):v for u,v in o.items()}
def sphere_pages(z,n=None,counts=None):
    P=pages(z)
    if n:assert z['n']==n and list(map(len,P))==counts
    assert all(len(r)==z['n'] for r in z['rot'])
    for p,r in zip(P,z['rot']):sphere(r,p)
    return P
def add(P,Q,m):
    for p,q in zip(P,Q):p.update(edge(m[u],m[v])for u,v in q)
def alias(pattern):
    m={};return ''.join(str(m.setdefault(c,len(m)))for c in pattern)
def mountword(old,w,m):
    f={}
    for a,b in m.items():
        if b not in old:continue
        assert f.setdefault(w[a],old[b])==old[b]
    assert len(f)==len(set(f.values()))
    D=set(range(9));f.update(zip(sorted(D-set(f)),sorted(D-set(f.values()))))
    d={b:f[w[a]]for a,b in m.items()}
    assert all(old.get(b,c)==c for b,c in d.items())
    return old|d

S=J['source'];FS=pages(S);E0=set.union(*FS)
a,b=S['holes'];rho=S['apex'];assert (a,b,rho)==(2,8,6)
C=set(range(6));H=[7,8,9,10,11]
assert {f for f in E0 if rho not in f}==clique(C)|{edge(i,j)for i,j in I.product(C,H)}|{edge(u,v)for u,v in zip(H,H[1:]+H[:1])}
assert {u for u in C|set(H) if edge(u,rho)not in E0}=={a,b} and edge(a,b) in E0
# In a nine-word the reference copies exactly one of two actual adjacent tips.
def monitor_board(Z,n,ec):
    P=sphere_pages(Z,n,ec);A=[set(map(tuple,p))for p in Z['core']]
    assert A[0]|A[1]==clique(range(8)) and not A[0]&A[1]
    U=set(range(8));cuts=[M(m)for m in Z['maps']];J0=[tuple(x)for x in Z['ghost']]
    for i,m in enumerate(cuts):
        assert len(m)==len(set(m.values()))==12 and set(m)==set(range(12))
        assert set(m.values())&U==set(J0[i]) and tuple(m[t]for t in (a,b))==J0[i]
        h=(J0[i] in A[1])^(edge(a,b)in FS[1]);add(A,FS[::-1]if h else FS,m)
        U.update(m.values())
    assert len(set(sum(Z['ghost'],[])))==4 and U==set(range(28))
    assert A==[set(map(tuple,p))for p in Z['base']]
    R=[m[rho]for m in cuts];assert R==Z['ref']
    G=Z['guards'];M0=Z['monitors'];V=set(G)
    assert G==[28,29,30,31,32] and M0==[33,34]
    p0={(28,29),(29,30),(30,31),(31,32),(28,32)}
    loop=[p0,clique(G)-p0]
    rr=[R[i]for i in Z['guard_refs']]
    assert all(set(sum(Z['ghost'],[]))<=set(s)for s in Z['seen'])
    for h in range(2):
        A[h]|=loop[h]|{edge(g,c)for g,c in I.product(G,[rr[h],M0[h]])}
        A[h]|={edge(u,M0[1-h])for u in Z['seen'][h]}
    if 'query'in Z:
        q=Z['query'];assert q==35
        Q0=set.union(*P)
        assert {u for u,v in Q0 if v==q}==set(Z['watch'])|set(M0)
        for h in range(2):
            assert edge(q,M0[1-h])in P[h]
            A[h]|={f for f in P[h]if q in f}
    assert A==P
    return P,cuts

D=set(range(9))
def replay(Z,cfg):
    P,MM=monitor_board(Z,*cfg)
    F=P[0]|P[1];G=Z['guards'];mon=Z['monitors']
    u,v=map(set,Z['seen']);T=u|v;K=u&v;D=set(range(9))
    for flags in I.product((0,1),repeat=2):
        w={u:u for u in range(8)}
        for i,c in enumerate(flags):
            x=S['table'][str(1<<c)];assert valid(x,E0,9) and x[rho]==x[(a,b)[c]]
            w=mountword(w,x,MM[i])
        M0=[w[u]for u in Z['ref']];assert len(set(M0))==2
        for gs in I.combinations(sorted(D-set(M0)),5):
            g=set(gs)
            for x,y in I.product(sorted(D-v-g),sorted(D-u-g)):
                p=w|dict(zip(G,gs))|dict(zip(mon,(x,y)))
                for q in ([None]if 'query' not in Z else sorted(D-set(Z['watch'])-{x,y})):
                    if q is not None:p=p|{Z['query']:q}
                    assert valid(p,F,9)
                    yield (tuple(M0),gs,x,y,q)
U=J['union7'];a0,b0=map(set,U['seen'])
assert a0|b0==set(range(1,8)) and a0&b0==set(sum(U['ghost'],[]))
W=list(replay(U,(35,[92,93])))
assert len(W)==88 and sum(x==y for _,_,x,y,_ in W)==48
ct0=ct1=0
for ref,gs,x,y,q in W:
    assert x!=y or x in {0,8}
    if len(set(gs)&((a0&b0)-set(ref)))==1:
        assert {3,4,6}<=set(gs)
        assert len(set(gs)&{0,8})==1 and x==y and {x}=={0,8}-set(gs)
        ct0+=1
    ct1+=int(x==y and x==8)
assert ct0==16
print('35/185: 88 exact modes, 48 equal monitors; single unchosen common-tip hit forces the residual one of {0,9th}')
R=J['query'];W=list(replay(R,(36,[94,96])))
assert R['watch']==[0,1,3,4,5,7] and len(W)==432
assert sum(x==y for _,_,x,y,_ in W)==288
print('36/190: 432 exact modes; fixed six-tip reader uses one of the two unwatched labels or the ninth hue')
