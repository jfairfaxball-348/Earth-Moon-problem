"""Replay the actual matching fans and verify all local projected constraints."""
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
    assert set(sum((Z['ghost'][i]for i in Z['guard_refs']),[])) <= set(Z['seen'][1-Z.get('phase',0)])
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
D=set(range(9))
C0=J['signed'];CP=pages(C0);CF=set.union(*CP);X,U,V,S0=map(tuple,C0['ports'])
s0,s1=S0;assert C0['n']==11 and s1==10
fold=lambda a:s0 if a==s1 else a
assert {edge(fold(a),fold(b))for a,b in CF}==clique(range(10))-{X,U,V}
assert all(len(set(z))==2 for z in (X,U,V,S0)) and len(set(X+U+V+S0))==8
assert all(a<b for p in CP for a,b in p)
assert CP[0]&clique(X+S0)=={edge(X[0],S0[0])}
assert CP[1]&clique(X+S0)=={edge(X[1],S0[1])}
for h,p in enumerate(CP):
    assert not any(X[1-h]in f or S0[1-h]in f for f in p)
# When s agrees and x is grounded false, folding s restores K10
# with just three disjoint nonedges. At least one of U,V must agree.
pat0=['0112','0122','0123']
def bits(w,o):return sum((w[a]==w[b])<<i for i,(a,b)in enumerate(o))
words={}
for k,w in J['rank1']['words'].items():
    ki,fi=k.split('-');o=int(fi)
    assert valid(w,CF,9) and alias(w[u]for u in X+S0)==ki
    assert bits(w,[U,V])==o
    words[ki,o]=w
assert set(words)=={(a,o)for a,o in I.product(pat0,range(4))if o or a!='0122'}
def host_words(Z,maps,sg):
    G=Z['guards'];mon=Z['monitors'];front=Z['ref']
    for ch in I.product((0,1),repeat=4):
        w={i:i for i in range(8)}
        for m,b in zip(maps,ch):
            w=mountword(w,S['table'][str(1<<b)],m)
        yield tuple(w[v]for v in front),w

def verify(name,n,hh,counts,hostcount):
    Z=J[name];B=Z['host'];B['phase']=Z['phase'];P,MM=monitor_board(B,55,hostcount)
    H=Z['phase'];T=set(B['seen'][1-H]);T1=set(B['seen'][H]);assert T1<=T
    G=B['guards'];m0=B['monitors'][H];Ps={int(t):p for t,p in Z['ground'].items()}
    assert set(Ps)==T and all(p in T-{t}for t,p in Ps.items())
    R=sphere_pages(Z,n,counts);PP=[p.copy()for p in P];F=R[0]|R[1];old=P[0]|P[1]
    Vs=set(range(55));Ms=[M(m)for m in Z['maps']];items=list(I.product(sorted(T),G))
    assert len(Ms)==len(items) and len(T)-3==hh
    for (t,g),m in zip(items,Ms):
        p=Ps[t]
        assert (m[X[0]],m[X[1]],m[S0[0]],m[S0[1]])==(m0,p,g,t)
        assert edge(m0,p)in P[1-H] and edge(m0,g)in P[H] and edge(p,t)in P[1-H]
        assert set(m)==set(range(11)) and len(set(m.values()))==11
        assert set(m.values())&Vs=={m0,p,g,t};Vs.update(m.values())
        add(PP,CP[::-1]if H else CP,m)
    assert Vs==set(range(n)) and PP==R
    # K5 uses five distinct colours and avoids both marked reference hues.
    # The monitor has at least one remaining colour, so |G and T| >= |T|-3.
    # These matches are injective; each activates its own output pair OR.
    # Conversely check every minimal matching certificate, no 2**(2*|G*T|)
    # mask enumeration. The local words give arbitrary remaining bits.
    count=0
    for refs,u in host_words(B,MM,S):
        bad={refs[i]for i in B['guard_refs']}
        assert len(bad)==2 and bad<=T
        C1=T-bad;nonT=D-T
        assert len(C1)==len(T)-2 and len(nonT)==6-hh
        for watched,guard in I.product(I.combinations(sorted(C1),hh),I.permutations(G,hh)):
            match=dict(zip(guard,watched))
            w=u|match|dict(zip(sorted(set(G)-set(guard)),sorted(nonT)))
            Gset=set(w[g]for g in G);A0=D-Gset-T;A1=D-Gset-T1
            assert len(A0)==1 and A0<=A1
            w|={m0:min(A0),B['monitors'][1-H]:min(A1)}
            assert valid(w,old,9)
            W=w
            for (t,g),m in zip(items,Ms):
                key=alias(w[m[a]]for a in X+S0)
                assert key=='0122' if w[g]==t else key in {'0112','0123'}
                # All permitted local words are checked above. Build one
                # full witness per placement of the minimal matching.
                W=mountword(W,words[key,1 if w[g]==t else 0],m)
            assert valid(W,F,9)
            count+=1
    assert count==16*(10 if hh==1 else 240)
    print(f'{n}/{sum(counts)}: exact rank-{hh} matching condition on {len(items)} paired flags; {count:,} minimal matching witnesses')
    return B,P,MM

B,P,MM=verify('rank1',195,1,[546,552],[146,152])
verify('rank3',265,3,[747,752],[147,152])

# The two-pair exact unordered set readout is smaller and separately native.
Z=J['direct'];Q=sphere_pages(Z,99,[266,274]);F=set.union(*Q)
O=Z['ore'];OP=pages(O);OE=set.union(*OP);O0,O1,O2=map(tuple,O['ports'])
A=Z['or_tile'];AP=pages(A);AF=set.union(*AP);A0,*elsep=map(tuple,A['ports'])
assert AF==clique(range(10))-set(map(tuple,A['ports']))
K=[p.copy()for p in P];Vs=set(range(55));maps=[M(m)for m in Z['maps']];leaf=[M(m)for m in Z['ormaps']]
g=Z['guard_labels'];t=Z['tip_labels'];assert (g,t)==([48,49],[2,6])
for j,(m,h)in enumerate(zip(maps,leaf)):
    assert [m[u]for u in O0+O1]==[g[0],t[j],g[1],t[1-j]]
    assert set(m.values())&Vs==set(g+t)
    Vs.update(m.values());add(K,OP,m)
    assert [h[u]for u in A0]==[m[u]for u in O2]
    assert set(h.values())&Vs=={m[u]for u in O2}
    Vs.update(h.values());add(K,AP,h)
assert K==Q and Vs==set(range(99))
words0=Z['ore_words']
assert set(words0)=={a+str(i)for a,i in I.product(['0011','0012','0110','0112','0120','0122','0123'],[0,1])if not(a=='0011' and i)}
for k,w in words0.items():
    assert valid(w,OE,9) and alias(w[u]for u in O0+O1)==k[:4] and str(bits(w,[O2]))==k[4]
q={b:a for a,b in (O0,O1,O2)}
F0={edge(q.get(a,a),q.get(b,b))for a,b in OE}
J0=set(sum((list(f)for f in F0),[]));H=[u for u in J0 if all(edge(u,v)in F0 for v in J0-{u})]
assert len(J0)==15 and len(F0)==79 and len(H)==4
# Identify all three comparisons: the quotient is K4 joined to a Hajós
# K6/K6 body. In five colours the tips of both K6-minus-edge lobes
# have to match the common root, contradicting the actual tip edge.
def hajos():
    def edge0(a,b):return edge(a,b)
    V=J0-set(H)
    for u in V:
        for L0 in I.combinations(sorted(V-{u}),5):
            L=set(L0);R=V-{u}-L
            for l,r in I.product(L,R):
                f=(clique(L|{u})-{edge0(l,u)})|(clique(R|{u})-{edge0(r,u)})|{edge0(l,r)}
                if f=={q for q in F0 if set(q)<=V}:return True
    return False
assert hajos()
# An Ore output is false exactly when its directed pair matches or
# optionally otherwise. C's OR3 then demands one of two output flags.
def OR(a):
    d={b:u for i,(u,b)in enumerate(A['ports'])if a>>i&1}
    R={}
    return [R.setdefault(d.get(u,u),len(R))for u in range(10)]
count=0;worst=0
for refs,w in host_words(B,MM,S):
    T=set(B['seen'][0]);c={refs[i]for i in B['guard_refs']}
    for gs in I.combinations(sorted(D-c),5):
        a=D-set(gs)-T
        if not a:continue
        for u,v in I.permutations(gs,2):
            w0=w|dict(zip(g,[u,v]))|dict(zip([x for x in B['guards']if x not in g],sorted(set(gs)-{u,v})))|dict(zip(B['monitors'],[min(a),max(a)]))
            for j,(m,h)in enumerate(zip(maps,leaf)):
                k=alias(w0[m[u]]for u in O0+O1)
                forced=(k=='0011');assert forced==(u==t[j] and v==t[1-j])
                b=0 if forced else 1
                w0=mountword(w0,words0[k+str(b)],m)
                w0=mountword(w0,OR(2 if forced else 1),h)
            assert valid(w0,F,9);count+=1;worst+=int(set([u,v])==set(t))
assert count==6400 and worst>0
print(f'99/540: exact unordered two-hue readout, {count:,} checked guard/reference contexts, {worst} active')

# Compress the rank-three fan by retaining only the TWO tips outside
# the two guarded pairs. Both remain eligible regardless of reference
# choices. Projecting out the other tiles leaves a 20-output OR:
# the other two eligible watched hues can always fill two distinct
# unretained matching rows, while at least one retained row is required.
Z=J['rank3'];B=Z['host'];H=Z['phase'];T=set(B['seen'][1-H]);M0=[M(m)for m in Z['maps']]
P0=set(sum((B['ghost'][k]for k in B['guard_refs']),[]))
extra=T-P0;assert extra=={0,7}
keep=set(range(55))
for (t,g),m in zip(I.product(sorted(T),B['guards']),M0):
    if t in extra:keep|=set(m.values())
new=dict(zip(sorted(keep),range(len(keep))))
assert len(keep)==125
sizes=[]
for p,r in zip(pages(Z),Z['rot']):
    A={edge(new[u],new[v])for u,v in p if {u,v}<=keep}
    R=[[new[v]for v in r[u]if v in keep]for u in sorted(keep)]
    sphere(R,A);sizes.append(len(A))
assert sum(sizes)==699
print('125/699: exact unconditional OR20 after keeping two always-eligible tip rows')
