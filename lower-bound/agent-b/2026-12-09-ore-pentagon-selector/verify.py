"""Independently replay the pivot guards and exact ring singleton projection."""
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


def edges(q):return set.union(*pages(q))
def model(E,V,k):
    N={u:{b if u==a else a for a,b in E if u in (a,b)}for u in V}
    C=next((s for s in I.combinations(V,6)if clique(s)<=E),())
    w=dict(zip(C,range(len(C))))
    def walk(t):
        if len(w)==len(V):return True
        L={u:{c for c in range(min(t+1,k))}-{w[v]for v in N[u]if v in w}for u in V if u not in w}
        u=min(L,key=lambda u:(len(L[u]),-len(N[u]),u))
        for c in sorted(L[u]):
            w[u]=c
            if walk(max(c+1,t)):return True
            del w[u]
        return False
    return walk(len(w))
def recolor(base,w,M):
    h={}
    for u,v in M.items():
        if v in base:
            if w[u] in h:assert h[w[u]]==base[v]
            h[w[u]]=base[v]
    assert len(h)==len(set(h.values()))
    h.update(zip(sorted(set(range(9))-set(h)),sorted(set(range(9))-set(h.values()))))
    O=base|{v:h[w[u]]for u,v in M.items()}
    assert all(O[u]==v for u,v in base.items())
    return O
def nand(q):
    E=edges(q);M={b:a for a,b in q['ports']}
    H={edge(M.get(u,u),M.get(v,v))for u,v in E}
    D=range(4,15)
    assert H==clique(range(4))|(clique(range(4,10))-{(4,5)})|(clique([4,*range(10,15)])-{(4,10)})|{(5,10)}|{(u,v)for u,v in I.product(range(4),D)}
    # A 5-colouring of the Hajós body equates both tips 5,10 to 4.
    # Their actual edge prevents it. The joined K4 needs four more.
    assert set(map(int,q['words']))==set(range((1<<len(q['ports']))-1))
    for k,w in q['words'].items():
        assert valid(w,E,9) and int(k)==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(q['ports']))
    for p,s in zip(pages(q),q['rot']):sphere(s,p)

Z=J['components'];R=Z['ring'];A=Z['selector'];T=Z['tile'];G=Z['base'];Q=J['quiet']
nand(T);nand(Q)
assert T['ports']==[[4,16],[5,17],[3,15]]
assert Q['ports']==[[0,15],[3,16]]
for a in [T,Q]:
    for j in (0,1):
        assert all(p[1-j]not in e for p in a['ports'][:-1] for e in a['pages'][j])

K=set(range(5,11));cyc=[0,2,1,3,4];s0,s1=map(set,R['phase'])
assert s0|s1=={0,1,2,4} and not s0&s1
u,v=R['probes'];h=R['pivot'];assert (u,v,h)==(11,12,8)
O=clique(K)|{edge(cyc[i],cyc[(i+1)%5])for i in range(5)}|{(u,v)for u,v in I.product(range(5),K)}
assert O==set(map(tuple,R['core']))
assert edges(R)==O|{(u,v)}|{edge(x,y)for x,B in [(u,s0),(v,s1)]for y in B|(K-{h})}
for p,q in zip(pages(R),R['rot']):sphere(q,p)
# Ring singleton at site 3 iff each probe sees the same pair of ring hues.
# When the spare is common, the actual probe edge forces exactly one h.
def ring_words():
    for j,s in enumerate(cyc):
        w={a:c for c,a in enumerate(sorted(K))}
        w.update({s:8,**{cyc[(j+i)%5]:6+i%2 for i in range(1,5)}})
        x=(set(range(6,9))-{w[a]for a in s0}).pop()
        y=(set(range(6,9))-{w[a]for a in s1}).pop()
        assert (x==y)==(s==3)
        for a,b in I.product((w[h],x),(w[h],y)):
            if a==b:continue
            g=w|{u:a,v:b};k=int(a==w[h])+2*int(b==w[h])
            assert valid(g,edges(R),9)
            yield s,k,g

E=edges(A);inv=A['inverter'];m={int(a):b for a,b in A['inverter_map'].items()}
ri,rj=inv['holes'];ref=inv['apex'];P=edges(inv)
assert edge(ri,rj) in P
assert {edge(m[a],m[b])for a,b in P}<=E
assert A['ports']==[[m[ref],m[ri]],[m[ref],m[rj]]]
assert not model(P|{edge(ref,ri),edge(ref,rj)},list(range(inv['n'])),9)
# The actual tip edge prevents both; the small inverter prevents neither.
for k,w in A['words'].items():
    assert valid(w,E,9) and int(k)==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(A['ports']))
assert set(map(int,A['words']))=={1,2}
for p,q in zip(pages(A),A['rot']):sphere(q,p)

Bb=J['binary'];M=[{int(a):b for a,b in q.items()}for q in Bb['map']];P=pages(R);V=set(range(13))
for p,m in zip(R['probes'],M):
    assert (m[0],m[15])==(h,p) and set(m.values())&V=={h,p}
    for j,q in enumerate(pages(Q)):P[j]|={edge(m[a],m[b])for a,b in q}
    V.update(m.values())
assert P==pages(Bb) and Bb['n']==43 and list(map(len,P))==[112,111]
for p,q in zip(P,Bb['rot']):sphere(q,p)
seen=set()
for s,k,w in ring_words():
    for flag in range(4):
        if flag&k:continue
        x=w
        for j,m in enumerate(M):x=recolor(x,Q['words'][str((k>>j&1)+2*(flag>>j&1))],m)
        assert valid(x,edges(Bb),9)
        seen.add((s,flag))
assert seen==set(I.product(range(5),range(4)))-{(3,3)}
print('NATIVE 43/223: 19 exact modes, both guards true excludes singleton 3')

P=pages(T);V=set(range(T['n']+2));M=[{int(a):b for a,b in q.items()}for q in G['maps']]
assert G['stand']==[18,19] and G['ring_slot']==0 and G['branch']==[0,0]
for j,(z,m) in enumerate(zip([R,A],M)):
    ref,tip=T['ports'][j];sp=18+j;p0=[h,u,v] if j==0 else [m0 for m0 in (A['ports'][0][0],A['ports'][0][1],A['ports'][1][1])]
    assert [m[x]for x in p0]==[ref,tip,sp]
    assert set(m.values())&V=={ref,tip,sp}
    D=pages(z);h0=int(edge(*p0[1:])not in D[1]);assert edge(*p0[1:])in D[1^h0]
    P[1].add(edge(tip,sp))
    for k in (0,1):P[k]|={edge(m[a],m[b])for a,b in D[k^h0]}
    V.update(m.values())
assert P==pages(G) and G['n']==63 and list(map(len,P))==[167,168]
for p,q in zip(P,G['rot']):sphere(q,p)
found=set()
for s,a,w in ring_words():
    for b,c in I.product((1,2),range(2)):
        flag=(a&1)+2*(b&1)+4*c
        if flag==7:continue
        x=dict(enumerate(T['words'][str(flag)]))
        x=recolor(x,w,M[0]);x=recolor(x,A['words'][str(b)],M[1])
        assert valid(x,edges(G),9)
        found.add((s,a+4*b+16*c))
assert len(found)==51

X=J['cross'];E0=edges(G);F=edges(X)
assert F==E0|{edge(a,b)for a,b in X['extra']} and len(X['extra'])==7
for p,q in zip(pages(X),X['rot']):sphere(q,p)
assert list(map(len,pages(X)))==[171,171] and X['n']==63
assert {tuple(map(int,s.split('-')))for s in X['words']}==found
assert X["inputs"]==[sorted([M[0][h],M[0][u]]),sorted([M[0][h],M[0][v]]),*[sorted([M[1][a],M[1][b]])for a,b in A["ports"]],sorted(T["ports"][-1])]
for key,w in X['words'].items():
    s,f=map(int,key.split('-'))
    ring=[w[M[0][u]]for u in range(5)]
    assert ring.count(w[M[0][s]])==1
    assert f==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(X['inputs']))
    assert valid(w,F,9)
print('NATIVE 63/335 and 63/342: exact 51 modes and genuine cross contacts')
