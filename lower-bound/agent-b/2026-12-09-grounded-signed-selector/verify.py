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

A=J['select'];B=J['tile'];Q=J['whole']
E=edges(A)
inv=A['inverter'];m={int(a):b for a,b in A['inverter_map'].items()}
r,s=inv['holes'];h=inv['apex'];G=edges(inv)
assert edge(r,s) in G and {edge(m[a],m[b])for a,b in G}<=E
assert A['ports']==[[m[h],m[r]],[m[h],m[s]]]
assert not model(G|{edge(h,r),edge(h,s)},list(range(inv['n'])),9)
for k,w in A['words'].items():
    assert valid(w,E,9) and int(k)==sum((w[a]==w[b])<<i for i,(a,b)in enumerate(A['ports']))
assert set(A['words'])=={'1','2'}
for p,r in zip(pages(A),A['rot']):sphere(r,p)

L=pages(B);F=L[0]|L[1];ports=B['ports'];sp=B['split']
assert ports==[[0,1],[2,3],[4,5],[sp,10]]
f=lambda a:sp if a==10 else a
# If s is true, merging its two copies recovers the positive K10
# minus matching. Thus some positive literal must be true.
assert {edge(f(a),f(b))for a,b in F}==clique(range(10))-{(0,1),(2,3),(4,5)}
assert len(F)==42 and all(len(p)==21 for p in L)
for p,i in zip(L,(0,1)):
    assert all(1-i not in q and (10 if i==0 else sp)not in q for q in p)
for k,w in B['words'].items():
    assert int(k)==sum((w[a]==w[b])<<j for j,(a,b)in enumerate(ports))
    assert valid(w,F,9)
assert set(map(int,B['words']))==set(range(16))-{8}

P=pages(A);V=set(range(A['n']));M=[{int(u):v for u,v in m.items()}for m in Q['maps']]
for j,(d,m,sw) in enumerate(zip(Q['ground'],M,Q['flips'])):
    assert edge(*d)in E and {m[u]for u in ports[0]}==set(d)
    assert {m[u]for u in ports[3]}==set(A['ports'][j])
    assert len(set(m.values()))==11 and set(m.values())&V==set(d+A['ports'][j])
    V.update(m.values())
    for h in (0,1):P[h]|={edge(m[u],m[v])for u,v in L[h^sw]}
assert V==set(range(50)) and P==pages(Q) and list(map(len,P))==[134,137]
for p,r in zip(P,Q['rot']):sphere(r,p)
U=P[0]|P[1]
modes=set()
for b,w0 in A['words'].items():
    b=int(b)
    for q in range(16):
        xs=[(q>>(2*j)&3)*2+8*(b>>j&1)for j in (0,1)]
        if 8 in xs:continue
        w=dict(enumerate(w0))
        for j,(mask,m) in enumerate(zip(xs,M)):
            S0={w0[m[u]]for u in ports[0]};S1={w0[m[u]]for u in ports[3]}
            assert not S0&S1
            w=recolor(w,B['words'][str(mask)],m)
        assert valid(w,U,9)
        tr=[(m[a],m[b])for m in M for a,b in ports[1:3]]
        assert q==sum((w[a]==w[b])<<i for i,(a,b)in enumerate(tr))
        modes.add((b,q))
assert len(modes)==24 and {m for b,m in modes}==set(range(1,16))
print('NATIVE 50/271: grounded positive OR4; 24 branchwise modes, 15 output masks')
