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


L=J['first'];X=J['second'];D=set(range(17))
B=[set(map(tuple,p))for p in L['base']];E=set.union(*B)
s=rb'P~fv{QHx^v^pA]A]b\zknB[{'
bits=[(c-63)>>k&1 for c in s[1:] for k in range(5,-1,-1)]
assert s[0]-63==17 and E=={(a,b)for n,(a,b)in enumerate((a,b)for b in range(17)for a in range(b))if bits[n]}
assert len(E)==84 and not B[0]&B[1]
assert all(any(pair in E for pair in I.combinations(t,2))for t in I.combinations(D,3))
# A proper 9-colouring of this source consists of eight nonedge pairs and
# one singleton; its lack of an independent triple also proves non-8.
def match(U):
    if not U:yield ();return
    a=min(U)
    for b in sorted(U-{a}):
        if edge(a,b) not in E:
            for t in match(U-{a,b}):yield ((a,b),*t)
def canonical(t):
    w={};return ''.join(str(w.setdefault(u,len(w)))for u in t)
O=pages(L);F0=O[0]|O[1];P=pages(X);F1=P[0]|P[1]
assert list(map(len,O))==[51,49] and L['n']==19
assert list(map(len,P))==[54,52] and X['n']==20
assert {x for x in F0 if set(x)<=D}==E and F0<=F1
assert L['ports']==[14,17,18] and X['ports']==[[17,18],[17,19]]
assert edge(18,19) in F1 and edge(17,18) not in F1 and edge(17,19) not in F1
def misses(F,a,b):
    return D-{v for v in D if edge(v,a)in F or edge(v,b)in F}
assert misses(F0,17,18)=={14} and misses(F1,17,19)=={13,16} and (13,16)in E
for G,Q in ((L,O),(X,P)):
    for p,r in zip(Q,G['rot']):sphere(r,p)
def lists(F,w,vs):
    for u in vs:
        yield set(range(9))-{w[v]for v in D if edge(u,v)in F}
proof0=set();proof1=set();count=0
for s in D:
    for M in match(D-{s}):
        count+=1;w={s:8,**{u:c for c,p in enumerate(M)for u in p}}
        assert valid(w,E,9)
        for a,b in I.product(*lists(F0,w,(17,18))):
            x=w|{17:a,18:b}
            assert valid(x,F0,9)
            proof0.add((s,canonical(x[u]for u in L['ports'])))
        for a,b,c in I.product(*lists(F1,w,(17,18,19))):
            if b==c:continue
            x=w|{17:a,18:b,19:c}
            assert valid(x,F1,9)
            proof1.add((s,int(a==b)+2*int(a==c)))
assert proof0==set(I.product(D,['001','010','012']))|{(14,'000')}
assert proof1=={(s,0)for s in D}|{(14,1),(13,2),(16,2)}
print('NATIVE 19/100: 52 exact singleton/three-site patterns; shared apex hue forces singleton 14')
print('NATIVE 20/106: 20 exact patterns; two true flags incompatible, actual shared tip edge')

Z=J['fan'];C=Z['base'];N=Z['tile'];G=Z['whole']
CP=pages(C);CF=CP[0]|CP[1];u=C['reference'];tips=C['tips'];CI=list(map(set,C['uncovered']))
assert C['n']==21 and list(map(len,CP))==[56,53]
assert CF&clique(D)==E and all(clique(S)<=E for S in CI)
assert misses(CF,u,tips[0])==CI[0]=={13,14}
assert misses(CF,u,tips[1])==CI[1]=={13,16}
assert misses(CF,u,tips[2])==CI[2]=={14,16}
assert all(not (set(f)<={u,*tips})for f in CF)
for p,r in zip(CP,C['rot']):sphere(r,p)
# Exact positive OR3: independent-set pairs are precisely the three missing
# edges of K10. Every proper nine-word must merge at least one pair, and
# merging any prescribed nonempty subset gives such a word.
NP=pages(N);pr=N['ports']; assert set.union(*NP)==clique(range(10))-set(map(tuple,pr))
assert sorted(sum(pr,[]))==list(range(6))
for j,p in enumerate(NP):assert not any(pr[0][1-j] in f for f in p)
M=[{int(a):b for a,b in m.items()}for m in G['maps']];V=set(range(C['n']));W=[p.copy()for p in CP]
for a,m in zip(tips,M):
    assert [m[v]for v in pr[0]]==[u,a] and set(m.values())&V=={u,a}
    V.update(m.values())
    for j,p in enumerate(NP):W[j]|={edge(m[x],m[y])for x,y in p}
assert V==set(range(G['n']))and W==pages(G) and list(map(len,W))==[119,116]
for p,r in zip(W,G['rot']):sphere(r,p)
F=W[0]|W[1]

profiles={}
for s in D:
    for p in match(D-{s}):
        w={s:8,**{v:i for i,f in enumerate(p)for v in f}}
        for L0 in I.product(*lists(CF,w,[u,*tips])):
            mask=sum((L0[0]==a)<<i for i,a in enumerate(L0[1:]))
            profiles.setdefault((s,mask),w|dict(zip([u,*tips],L0)))
assert set(profiles)=={(s,m)for s in D for m in range(8) if all(s in CI[i] for i in range(3)if m>>i&1)}
print('NATIVE 21/109: exact non-Helly NAND3, pairwise true flags name the donor singleton')

def or_word(m):
    Q={b:a for i,(a,b)in enumerate(pr)if m>>i&1}
    V={};X=[]
    for u in range(10):X.append(V.setdefault(Q.get(u,u),len(V)))
    assert valid(X,set.union(*NP),9)
    return X
def merge(W,w,M):
    h={}
    for a,b in M.items():
        if b in W:
            if w[a]in h:assert h[w[a]]==W[b]
            h[w[a]]=W[b]
    assert len(h)==len(set(h.values()))
    h.update(zip(sorted(set(range(9))-set(h)),sorted(set(range(9))-set(h.values()))))
    return W|{b:h[w[a]]for a,b in M.items()}
found={}
for (s,m),w in profiles.items():
    for k in range(64):
        if (s,k) in found:continue
        tt=[(m>>i&1)|((k>>(2*i)&3)<<1)for i in range(3)]
        if not all(tt):continue
        x=w
        for Q,L0 in zip(tt,M):x=merge(x,or_word(Q),L0)
        assert valid(x,F,9)
        found[s,k]=x
assert set(found)=={(s,k)for s in D for k in range(64) if all(s in CI[i] for i in range(3)if (k>>(2*i))&3==0)}
assert len(found)==522 and {k for s,k in found}==set(range(1,64))
print('NATIVE 45/235: exact OR6 with 522 singleton/flag modes')
