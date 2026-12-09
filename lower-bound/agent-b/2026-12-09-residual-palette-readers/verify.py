"""Replay native guard-return palette readers and exact ordinary-nine projections."""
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
    assert sorted(sum(Z['ghost'],[]))==list(range(8)) and U==set(range(48))
    assert A==[set(map(tuple,p))for p in Z['base']]
    R=[m[rho]for m in cuts];assert R==Z['ref']
    G=Z['guards'];M0=Z['monitors'];V=set(G)
    assert G==[48,49,50,51,52] and M0==[53,54]
    p0={(48,49),(49,50),(50,51),(51,52),(48,52)}
    loop=[p0,clique(G)-p0]
    rr=[R[i]for i in Z['guard_refs']]
    assert Z['seen'][0]==Z['seen'][1]==sorted(set(sum((Z['ghost'][i]for i in Z['guard_refs']),[])))
    for h in range(2):
        A[h]|=loop[h]|{edge(g,c)for g,c in I.product(G,[rr[h],M0[h]])}
        A[h]|={edge(u,M0[1-h])for u in Z['seen'][h]}
    if 'query'in Z:
        q=Z['query'];assert q==55
        Q0=set.union(*P)
        assert {u for u,v in Q0 if v==q}==set(Z['watch'])|set(M0)
        for h in range(2):
            assert edge(q,M0[1-h])in P[h]
            A[h]|={f for f in P[h]if q in f}
    assert A==P
    return P,cuts

D=set(range(9))
I0=J['sym'];P0,MM=monitor_board(I0,55,[146,152])
I1=J['reader'];P1,NN=monitor_board(I1,56,[151,155]);assert I1['watch']==[0,1,2,3,5,7]
def states(Z,cuts):
    P=set.union(*pages(Z))
    for choice in I.product((0,1),repeat=4):
        w={u:u for u in range(8)}
        for i,flag in enumerate(choice):
            word=S['table'][str(1<<flag)]
            assert valid(word,E0,9) and word[rho]==word[(a,b)[flag]]
            w=mountword(w,word,cuts[i])
        rr=tuple(w[u]for u in Z['ref']);assert len(set(rr))==4
        D0={rr[i]for i in Z['guard_refs']};T0=set(Z['seen'][0]);U=T0-D0
        assert len(U)==2
        for gs in I.combinations(sorted(D-D0),5):
            G=set(gs);X=D-G-T0
            if not X:continue
            assert len(X)==len(U&G) in (1,2)
            y=w|dict(zip(Z['guards'],gs))
            for u,v in I.product(sorted(X),repeat=2):
                Y=y|dict(zip(Z['monitors'],[u,v]))
                assert valid(Y,{f for f in P if max(f)<55},9)
                yield (rr,gs,u,v),Y

base=dict(states(I0,MM));assert len(base)==800
assert sum(u==v for _,_,u,v in base)==480
read={}
for x,w in states(I1,NN):
    for q in sorted(D-set(I1['watch'])-set(x[2:])):
        w0=w|{55:q};assert valid(w0,set.union(*P1),9);read[(*x,q)]=w0
assert len(read)==1728 and sum(x[2]==x[3]for x in read)==1152
print('55/298: 800 exact guard/monitor modes; 56/306: 1,728 exact modes with an actual three-colour reader')

O=J['ore'];OP=sphere_pages(O,70,[189,194]);OE=set.union(*OP)
T=O['tile'];TP=pages(T);TE=set.union(*TP);OT=M(O['tilemap'])
p0,p1,out=map(tuple,T['ports']);s0,s1=[tuple(OT[u]for u in p)for p in (p0,p1)]
assert (s0,s1)==((55,53),(54,55)) and set(OT)==set(range(18))
assert not any(set(f)&set(p0) and set(f)&set(p1)for f in TE)
H=[q.copy() for q in P1]
for p in H:p.difference_update(map(tuple,O['removed']))
add(H,TP[::-1]if O['flip'] else TP,OT)
assert H==OP and set(OT.values())&set(range(56))=={53,54,55}
assert len(set(OT.values()))==17
outG=tuple(OT[u]for u in out)
W0=O['words'];cTo={v:u for u,v in OT.items()}
data={(''.join(k[:3]),int(k[3])):w for k,w in W0.items()}
pat=['000','001','010','011','012']
assert set(data)=={(p,o)for p,o in I.product(pat,range(2))if not(o and p[1]=='0')}
for (p,o),w in data.items():
    assert valid(w,TE,9) and tuple(w[cTo[v]]for v in [55,53,54])==tuple(map(int,p))
    assert w[p0[0]]==w[p1[1]] and int(w[out[0]]==w[out[1]])==o
# Independent local exclusion: glue y with m0 and the third comparison's
# endpoints. Fix the colours of the resulting literal K9 and finish by
# exhaustive list branching. No colouring of that quotient exists.
u,v=outG
bad={53:55,v:u}
Q={edge(bad.get(OT[a],OT[a]),bad.get(OT[b],OT[b]))for a,b in TE}
assert all(a!=b for a,b in Q)
VV=sorted(set(sum((list(f)for f in Q),[])))
cl=next(C for C in I.combinations(VV,9)if clique(C)<=Q)
nei={u:{v for v in VV if edge(u,v)in Q}for u in VV}
def extend(w,S):
    if not S:return True
    u=min(S,key=lambda u:len(D-{w[v]for v in nei[u]if v in w}))
    return any(extend(w|{u:c},S-{u})for c in D-{w[v]for v in nei[u]if v in w})
assert not extend(dict(zip(cl,range(9))),set(VV)-set(cl))
modes={}
for x,w in states(I1,NN):
    for y in sorted(D-set(I1['watch'])):
        q=alias([y,*x[2:]])
        for o in range(2):
            if (q,o)not in data:continue
            X=mountword(w|{55:y},data[q,o],OT);assert valid(X,OE,9)
            modes[(*x,y,o)]=X
assert len(modes)==4320
print('70/383:',len(modes),'exact modes; if reader and first monitor agree, closed Ore output is false')

L=J['lift'];LP=sphere_pages(L,78,[210,215]);LE=set.union(*LP)
A=L['tile'];AP=pages(A);AF=set.union(*AP);am=M(L['mapping']);ports=A['ports']
assert AF==clique(range(10))-set(map(tuple,ports)) and sorted(sum(ports,[]))==list(range(6))
assert tuple(am[u]for u in ports[0])==outG and set(am.values())&set(range(70))==set(outG)
PP=[p.copy()for p in OP];add(PP,AP,am);assert PP==LP
# Build the C OR3 witnesses without any solver; equal pairs use the first
# endpoint's label. No other merges are possible in the abstract tile.
def orword(a):
    w={v:u for i,(u,v)in enumerate(ports)if a>>i&1}
    d={};z=[d.setdefault(w.get(i,i),len(d))for i in range(10)]
    assert valid(z,AF,9);return z
fan={}
for q,w in modes.items():
    for flags in range(4):
        k=q[-1]+2*flags
        if not k:continue
        x=mountword(w,orword(k),am);assert valid(x,LE,9)
        fan[(*q[:-1],flags)]=x
assert all(key[-1]>0 for key in fan if key[-2]==key[2])
assert len(fan)==9120
print('78/425:',len(fan),'projected two-output modes; reader=first monitor forces the positive pair OR')

K=J['positive'];KP=sphere_pages(K,79,[214,219]);KE=set.union(*KP)
T0=K['source'];KP0=pages(T0);KF=set.union(*KP0);km=M(K['mapping'])
PO=T0['ports'][2:];VV=set(range(T0['n']))-set(sum(T0['ports'][:2],[]))
assert len(VV)==9 and {f for f in KF if set(f)<=VV}==clique(VV)-set(map(tuple,PO))
assert set(km.values())&set(range(70))=={53,54,55}
QQ=[p.copy()for p in OP];add(QQ,KP0[::-1]if K['flip'] else KP0,km);assert QQ==KP
C0={v:u for u,v in km.items()}
V0={km[u]for u in VV};FF={edge(km[u],km[v])for u,v in KF}
no=[V0-{b for b in V0 if edge(a,b)in FF}for a in [55,53,54]]
assert all(no)and sum(map(len,no))==len(set.union(*no))==9
# Four cold comparisons leave the nine body labels all distinct;
# the three terminal lists are then disjoint. The table covers all other modes.
DW={}
for k,w in K['words'].items():
    p,o=k.split('-');o=int(o)
    assert valid(w,KF,9)
    assert alias([w[C0[u]]for u in [55,53,54]])==p
    assert sum((w[u]==w[v])<<i for i,(u,v)in enumerate(PO))==o
    h={}
    for a,b in km.items(): assert h.setdefault(b,w[a])==w[a]
    DW[p,o]=w
assert set(DW)=={(p,o)for p,o in I.product(pat,range(16))if o or p=='012'}
exact=0
for q,w in modes.items():
    p=alias([q[4],q[2],q[3]])
    for i in range(16):
        if (p,i)not in DW:continue
        x=mountword(w,DW[p,i],km);assert valid(x,KE,9);exact+=1
assert exact==65952
print('79/433:',exact,'mixed modes; repeated reader/monitor hue forces a positive four-output disjunction')
