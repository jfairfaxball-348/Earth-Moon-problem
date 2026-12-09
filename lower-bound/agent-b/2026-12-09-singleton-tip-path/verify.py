"""Replay labelled sphere rotations and exact output relations of the singleton tip path."""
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

Z=J['stem'];P=pages(Z);F=P[0]|P[1];D=set(range(17))
B=pages({'pages':Z['base']});E=set.union(*B)
assert len(E)==84 and E=={f for f in F if set(f)<=D}
assert all(any(f in E for f in I.combinations(t,2))for t in I.combinations(D,3))
assert Z['n']==21 and list(map(len,P))==[56,55]
for p,r in zip(P,Z['rot']):sphere(r,p)
h=Z['reference'];T=Z['tips'];C=list(map(set,Z['uncovered']))
assert (h,T)==(17,[18,19,20])
assert C==[{13,14},{13,16},{14,16}]
assert {f for f in F if set(f)<={h,*T}}=={(18,20),(19,20)}
for u,O in zip(T,C):
    assert O==D-{x for x in D if edge(x,u) in F or edge(x,h)in F}
    assert clique(O)<=E
# An eight-colour word is impossible (alpha=2, n=17). In a
# nine-word the old 17 labels have one singleton and eight pairs.
# An agreeing comparison uses an old colour completely absent
# from both apex neighbourhoods, hence a singleton in C_i.
def allowed(s,m):
    return m&5!=5 and m&6!=6 and all(s in C[i]for i in range(3)if m>>i&1)
need={(s,m)for s in D for m in range(8)if allowed(s,m)}
assert len(need)==24
def match(U):
    if not U:yield ();return
    a=min(U)
    for b in sorted(U-{a}):
        if edge(a,b) not in E:
            for t in match(U-{a,b}):yield ((a,b),*t)
def mask(w):
    return sum((w[h]==w[t])<<i for i,t in enumerate(T))
adj=[[v for v in D if edge(u,v)in F]for u in [h,*T]]
profiles={}
for s in sorted(D):
    for M in match(D-{s}):
        w={s:8,**{u:c for c,p in enumerate(M)for u in p}}
        for Q in I.product(*(set(range(9))-{w[v]for v in row}for row in adj)):
            if Q[1]==Q[3] or Q[2]==Q[3]:continue
            x=w|dict(zip([h,*T],Q));assert valid(x,F,9)
            assert allowed(s,mask(x));profiles[s,mask(x)]=x
        if all((s,m)in profiles for m in range(8)if allowed(s,m)):break
assert set(profiles)==need
print('21/111: literal tip path, 24 exact singleton/switch modes')

O=J['tile'];OP=pages(O);OF=OP[0]|OP[1];A=list(map(tuple,O['ports']))
assert O['n']==10 and OF==clique(range(10))-set(A) and len(set(sum(O['ports'],[])))==6
for i,q in enumerate(OP): assert not any(A[0][1-i]in f for f in q)
def orword(k):
    w=list(range(10))
    for i,(a,b)in enumerate(A):
        if k>>i&1:w[b]=w[a]
    w={i:c for i,c in enumerate(tuple(dict.fromkeys(w)).index(x)for x in w)}
    assert valid(w,OF,9);return w
def transfer(w,l,M):
    p={}
    for a,b in M.items():
        if b not in w:continue
        assert p.setdefault(l[a],w[b])==w[b]
    assert len(p)==len(set(p.values()))
    p.update(zip(sorted(set(range(9))-set(p)),sorted(set(range(9))-set(p.values()))))
    return w|{b:p[l[a]]for a,b in M.items()}
def insert(P,p0,M): 
    for p,q in zip(P,p0):p.update(edge(M[a],M[b])for a,b in q)
def maps(K):return [{int(a):b for a,b in m.items()}for m in K]
def verify_board(G,Q,profiles):
    Ms=maps(G['or_maps']);V=set(range(G['n']-24));K=[p.copy()for p in Q]
    for u,M in zip(T,Ms):
        assert [M[v]for v in A[0]]==[h,u] and set(M.values())&V=={h,u}
        assert set(M)==set(range(10)) and len(set(M.values()))==10
        V.update(M.values());insert(K,OP,M)
    assert V==set(range(G['n'])) and K==pages(G)
    for p,r in zip(K,G['rot']):sphere(r,p)
    return K,Ms

G=J['positive']; R,Ms=verify_board(G,P,profiles)
assert G['n']==45 and list(map(len,R))==[119,118]
out=set()
for (s,m),w in profiles.items():
    for k in range(64):
        q=[((m>>i)&1)|(((k>>(2*i))&3)<<1)for i in range(3)]
        if not all(q):continue
        x=w
        for u,M in zip(q,Ms):x=transfer(x,orword(u),M)
        assert valid(x,R[0]|R[1],9);out.add((s,k))
assert {k for _,k in out}=={k for k in range(64)if k&51 and k&60}
print('45/237:',len(out),'singleton/output modes;',len({k for _,k in out}),'output masks; exactly (P0 or P2) and (P1 or P2)')

S=J['dual']
if S:
    T0=J['signed'];TP=pages(T0);TF=set.union(*TP);L=list(map(tuple,T0['ports']))
    s0,s1=L[-1]; assert T0['n']==11 and s1==10
    f=lambda u: s0 if u==s1 else u
    assert {edge(f(a),f(b))for a,b in TF}==clique(range(10))-set(L[:3])
    assert all(edge(a,b) not in TF for a,b in L) and len(TF)==42
    # x is grounded false. If s agrees, folding recovers K10 minus its
    # three pairs, so at least one of the two positive outputs agrees.
    tw={int(k):w for k,w in T0['words'].items()}
    assert set(tw)==set(range(16))-{8}
    for k,w in tw.items():
        assert valid(w,TF,9) and sum((w[a]==w[b])<<i for i,(a,b)in enumerate(L))==k
        assert {w[u]for u in L[0]}.isdisjoint({w[u]for u in L[-1]})
    K=[p.copy()for p in P];V=set(range(21));TM=maps(S['maps'])
    for i,M,g,f in zip(S['groups'],TM,S['ground'],S['flips']):
        assert edge(*g)in F and set(M[u]for u in L[0])==set(g)
        assert {M[u]for u in L[-1]}=={h,T[i]}
        assert set(M)==set(range(11)) and len(set(M.values()))==11
        assert set(M.values())&V=={*g,h,T[i]};V.update(M.values())
        insert(K, TP[::-1]if f else TP,M)
    assert K==pages(S)
    board=S['board'];Q,MM=verify_board(board,K,profiles)
    assert V==set(range(board['n']-24))
    W={tuple(map(int,k.split(','))):dict(enumerate(v))for k,v in S['stem_words'].items()}
    assert set(W)==need
    for (s,m),w in W.items():
        assert valid(w,F,9) and mask(w)==m
        assert [v for v in sorted(D)if sum(w[v]==w[u]for u in D)==1]==[s]
        for i,M in zip(S['groups'],TM):
            assert {w[M[u]]for u in L[0]}.isdisjoint({w[M[u]]for u in L[-1]})
    out=set()
    for (s,m),w in W.items():
        # Each local permitted pattern extends this same stem word.
        # Exterior interiors are pairwise disjoint, so the products are exact.
        for i,M in enumerate(MM):
            for x in range(4):
                k=((x<<1)|((m>>i)&1))
                if k: assert valid(transfer(w,orword(k),M),{edge(M[a],M[b])for a,b in OF},9)
        for i,M in zip(S['groups'],TM):
            for x in range(4):
                k=(x<<1)|(((m>>i)&1)<<3)
                if k!=8:assert valid(transfer(w,dict(enumerate(tw[k])),M),{edge(M[a],M[b])for a,b in TF},9)
        for a in range(64):
            if any(not ((m>>i&1)or (a>>(2*i)&3))for i in range(3)):continue
            for b in range(1<<(2*len(TM))):
                if any((m>>i&1)and not (b>>(2*j)&3)for j,i in enumerate(S['groups'])):continue
                out.add((s,a,b))
    print(f"{board['n']}/{sum(map(len,Q))}: mixed signed groups {S['groups']}; {len(out)} exact singleton/output modes; {len({(a,b)for _,a,b in out})} projected masks")
    expected={(s,a,b) for s in D for a in range(64) for b in range(64)
              if a&51 and a&60
              and all((a>>(2*i)&3) or ((b>>(2*i)&3) and s in C[i]) for i in range(3))}
    assert S['groups']==[0,1,2] and out==expected and len(out)==32076
    assert len({(a,b)for _,a,b in out})==3132
