"""Standard-library certificate for the three-site hinge and four named banks."""
from itertools import combinations,product
from pathlib import Path
import json
from rotation import rotation
D=json.loads(Path(__file__).with_name('certificate.json').read_text())
def e(a,b):return tuple(sorted((a,b)))
def K(V):return set(combinations(sorted(V),2))
def edges(P):return set(map(tuple,P))
def draw(d):
    L=list(map(edges,d['pages']))
    assert len(L)==2 and not L[0]&L[1]
    for R,P in zip(d['rot'],L,strict=True):
        assert len(R)==d['n'] and all(0<=a<b<d['n']for a,b in P);rotation(R,P)
    return L[0]|L[1]
def proper(E,w,n):
    assert len(w)==n and set(w)<=set(range(9)) and all(w[u]!=w[v]for u,v in E)
def body():
    C=list(range(4,9))
    return K(range(4))|{e(a,b)for a,b in product(range(4),C)}|{e(C[i],C[(i+1)%5])for i in range(5)}
def nand(d):
    E=draw(d);F=[tuple(p)for p in d['flags']]
    assert d['n']==15 and len(E)==62 and F==[(9,13),(10,14),(11,12)]
    assert E&K(range(9))==body()
    assert all(any(e(a,b)in E for b in g)for a,g in product(range(9),F))
    assert all(any(e(a,b)in E for a,b in product(g,h))for g,h in combinations(F,2))
    return E
def trans(E,M):return {e(M[u],M[v])for u,v in E}
def mp(d):return {int(k):v for k,v in d.items()}
def bind(w,M,col):
    for u,v in M.items():
        if v in w:assert w[v]==col[u]
        w[v]=col[u]
def rename(P):
    P=dict(P);assert len(P)==len(set(P.values()))
    P.update(zip(sorted(set(range(9))-P.keys()),sorted(set(range(9))-set(P.values()))))
    return P
A,B,H,N=D['seedA'],D['seedB'],D['head'],D['neg']
EA,EB0,EH,EN=draw(A),draw(B),draw(H),nand(N)
ET=nand(A['orig_tile']);Trim=draw(A['trim'])
L0=[tuple(p)for p in A['trim']['flags']]
assert L0==[(2,4),(6,7),(5,10)]
assert Trim&K(range(5))==K(range(5))-{(2,4)}
assert Trim&K(range(5,11))==K(range(5,11))-set(L0[1:])
for v in range(5,11):
    G={u for u in range(5)if e(u,v)in Trim}
    assert G in ({0,1,2,3},{0,1,3,4})
T=mp(A['tile_embed']);M=mp(A['mapping'])
assert len(set(T.values()))==15 and set(range(11))&set(T.values())=={5,6,7,10}
assert set(M)==set(range(22)) and M[20]==M[21] and len(set(M.values()))==21
assert all(M[u]==u for u in range(21))
assert EA==trans(Trim|trans(ET,T),M)
F=[tuple(p)for p in A['flags']]
assert e(M[T[11]],M[T[12]])==(20,20)
assert {e(M[T[p]],M[T[q]])for p,q in A['orig_tile']['flags'][:2]}==set(F[1:])
# Trim: when X agrees, at least one of its two outputs agrees.
# Folded NAND: both outputs cannot agree, because its third flag is fused.
assert set(A['words'])=={'0','2','3','4','5'}
for k,w in A['words'].items():
    proper(EA,w,21);assert int(k)==sum((w[u]==w[v])<<i for i,(u,v)in enumerate(F))
X=mp(H['Amap']);Y=mp(H['Bmap']);a,b,z=H['shared']
assert [X[u]for u in F[0]]==[a,b] or [X[u]for u in F[0]]==[b,a]
assert [Y[u]for u in (6,8,2)]==[a,b,z] and X[H['source']]==z
assert len(set(X.values()))==len(X)==21 and len(set(Y.values()))==len(Y)==10
assert set(X.values())&set(Y.values())=={a,b,z}
R=set(range(11,16));G={0,2,6,7,8};J=[tuple(p)for p in B['holes']]
assert J==[(12,13),(11,15)]
EB=EB0&K(R|G)
assert EB==(K(G)-{(6,8)})|(K(R)-set(J))|{e(u,v)for u,v in product(R,G)}
# Trimmed B: when X differs, at least one of its two outputs agrees.
assert EH==trans(EA,X)|trans(EB,Y) and len(EH)==146 and H['n']==28
O=[e(Y[u],Y[v])for u,v in J]+[e(X[u],X[v])for u,v in F[1:]]
assert all(e(z,p)in EH for q in O for p in q)
W=N['words']
assert set(W)=={f'{b},{c}'for b,c in product(range(2),range(9))if (b,c)!=(1,0)}
for k,w in W.items():
    u,v=map(int,k.split(','));proper(EN,w,15)
    assert (w[9],w[13],w[11],w[12])==(1,1 if u else 2,0,v) and w[10]==w[14]
Pin=D["pinned"];Epin=draw(Pin)
assert Epin==EH|{O[2]} and O[2] not in EH and len(Epin)==147
for D0 in D['boards']:
    n=D0['n'];E=draw(D0);V=set(range(28));T0=list(map(edges,Pin['pages']))
    for R0 in D0['readers']:
        P=mp(R0['map']);i=R0['group'];u,v=R0['inputs'];y=R0['centre'];h=R0['phase']
        assert e(u,v)==O[i] and R0['pivot']==z and [P[k]for k in (9,13,11,12)]==[u,v,z,y]
        assert set(P)==set(range(15)) and len(set(P.values()))==14 and P[10]==P[14]
        assert V&set(P.values())=={u,v,z}
        V|=set(P.values())
        RR=[trans(edges(N['pages'][j^h]),P)for j in range(2)]
        for j in range(2):
            assert not RR[j]&T0[1-j] and RR[j]&T0[j]==({e(u,z)}if j==h else set())
        T0=[T0[j]|RR[j]for j in range(2)]
    assert V==set(range(n)) and T0==list(map(edges,D0['pages']))
    def word(row):
        # Normalize only the actual common hinge, not the private readers.
        hit=[any(c==0 for q,c in zip(D0['readers'],row)if q['group']==i)for i in range(4)]
        if all(hit[i]for i in (0,1,3)):return None
        hot=hit[0] and hit[1]
        p=[False,False];q=[False,False]
        if not hot:p[hit[:2].index(False)]=True
        if hot:q[1]=True
        key=str(hot+2*q[0]+4*q[1])
        w={z:0,a:1,b:1 if hot else 2};aw=A['words'][key]
        awn=rename({aw[u]:w[X[u]]for u in (F[0][0],F[0][1],H['source'])})
        bind(w,X,[awn[c]for c in aw])
        for u in sorted(G):
            if Y[u] not in w:w[Y[u]]=min(set(range(9))-{w[Y[v]]for v in G if Y[v]in w})
        reps={v:v for v in R}
        for (u,v),b0 in zip(J,p):
            if b0:reps[v]=u
        slot=dict(zip(sorted(set(reps.values())),sorted(set(range(9))-{w[Y[v]]for v in G})))
        for u in R:w[Y[u]]=slot[reps[u]]
        for R0,c in zip(D0['readers'],row):
            u,v=R0['inputs'];P={0:0,1:w[u]}
            if w[v]!=w[u]:P[2]=w[v]
            h=next((j for j,v0 in P.items()if v0==c),None)
            if h is None:h=min(set(range(9))-set(P));P[h]=c
            assert c in range(9)
            col=rename(P);ww=W[f'{int(w[u]==w[v])},{h}']
            bind(w,mp(R0['map']),[col[v0]for v0 in ww])
        w=[w[u]for u in range(n)];proper(E,w,n)
        return w
    m=len(D0['readers'])
    if m==3:
        assert sum(word(row)is not None for row in product(range(9),repeat=3))==728
    else:
        for hit in product(range(2),repeat=m):
            row=[0 if h else 1 for h in hit]
            both=all(any(h and r['group']==j for h,r in zip(hit,D0['readers']))for j in (0,1,3))
            assert (word(row)is None)==both
    print(f'{n}/{len(E)} native, exact three-bank pinned complement',list(map(len,T0)))
