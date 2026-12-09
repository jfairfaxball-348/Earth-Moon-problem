"""Palette-rail proof and literal native quota-shuttle replay."""
import itertools as I
from collections import Counter
from pathlib import Path
import json

J=json.loads(Path(__file__).with_name('certificate.json').read_text())
def e(a,b):return tuple(sorted((a,b)))
def k4(a):return {e(u,v)for u,v in I.combinations(a,2)}
def es(a):return set(map(tuple,a))
def proper(w,E,k):
    return all(0<=w[a]<k and 0<=w[b]<k and w[a]!=w[b]for a,b in E)

def rotating(R,E):
    T={(u,v)for u,row in enumerate(R)for v in row}
    assert len(T)==sum(map(len,R)) and all(u!=v and (v,u)in T for u,v in T)
    assert {e(u,v)for u,v in T}==E
    V=set(range(len(R)))
    while V:
        x=min(V);S={x};L=[x]
        for u in L:
            for v in R[u]:
                if v not in S:S.add(v);L.append(v)
        V-=S
        D={(u,v)for u,v in T if u in S};m=len(D)//2;f=int(not D)
        while D:
            d=a,b=min(D)
            while (a,b)in D:
                D.remove((a,b));a,b=b,R[b][(R[b].index(a)+1)%len(R[b])]
            assert (a,b)==d
            f+=1
        assert len(S)-m+f==2

def verify_target(t):
    E=es(t['edges']);A=list(zip(*t['roots']));B=t['bodies']
    assert A==[tuple(range(2,16,2)),tuple(range(3,16,2))] and len(B)==7
    assert all(len(set(body))==6 and min(body)>=16 for body in B)
    assert set(range(t['n']))==set(range(16))|set().union(*map(set,B))
    count=Counter(u for b in B for u in b)
    assert all(sum(count[u]>1 for u in b)<=1 for b in B)
    left,right=[k4(S[:4]) for S in A]
    for j in range(3):
        left|={e(A[0][4+j],A[0][a])for a in range(4)if a!=j}
        right|={e(A[1][4+j],A[1][a])for a in range(4)if a!=(j+1)%3}
    assert [left,right]==list(map(es,t['rails']))
    U=left|right|{(0,1)}|es(t['roots'])
    for i,S in enumerate(B):
        U|=k4(S)|{e(u,v)for u,v in I.product([0,1,*t['roots'][i]],S)}
    assert U==E and proper(t['word'],E,10)
    option=[]
    for X in I.product((0,1),repeat=7):
        # In a nine-colouring choose one endpoint from each pair with a
        # pivot hue: four distinct root hues leave only five for its K6.
        # Three same-rail selections in a triangle need three pivot hues.
        if sum(X[:4])!=2:continue
        # Choose X=1 on left. Central selection is exactly two.
        # Left tip sees the face opposite i: X_tip <= X_i.
        # Right tip sees the face opposite i+1: X_tip >= X_i+1.
        if all(X[i]>=X[4+i]>=X[(i+1)%3]for i in range(3)):option.append(X)
    assert not option
    print('EXACT TEN, full two-layer split unverified:',t['n'],len(E))

for t in J['exact']:verify_target(t)
# For the disjoint-arm target, a hereditary Euler certificate follows
# analytically from the max rail degree and the convex body contribution.
t=J['exact'][0]
assert all(len(set(a)&set(b))==0 for a,b in I.combinations(t['bodies'],2))
for rail in t['rails']:assert max(Counter(u for e0 in rail for u in e0).values())<=6
for k in range(5):
    assert max(s*(s-1)//2+(k-6)*s for s in range(7))==max(0,6*k-21)

A=J['native'];V=list(range(A['n']));P=list(map(es,A['pages']));E=set.union(*P)
assert not P[0]&P[1] and A['roots']==[[2,3],[10,11]]
assert A['arms']==[[4,5,6,7,8,9],[4,12,13,14,15,16]]
H={(0,1)}|es(A['roots'])
for g,B in zip(A['roots'],A['arms']):
    H|=k4(B)|{e(a,b)for a,b in I.product([0,1,*g],B)}
assert es(A['extra'])=={(5,10),(7,10),(5,11)} and E==H|es(A['extra'])
for p,r,s in zip(P,A['rot'],A['apert']):
    rotating(r,p);rotating(s,p|{(0,1)})

N={u:{b if u==a else a for a,b in E if u in (a,b)}for u in V}
R=[0,1,2,3,10,11]
def partitions(n,w=()):
    if not n:yield w;return
    for x in range(max(w,default=-1)+2):yield from partitions(n-1,w+(x,))

def extension(k,W):
    if any(a in W and b in W and W[a]==W[b]for a,b in E):return None
    W=W.copy()
    def go():
        if len(W)==len(V):return W.copy()
        L={u:set(range(k))-{W[v]for v in N[u]if v in W}for u in V if u not in W}
        u=min(L,key=lambda v:(len(L[v]),-len(N[v]),v))
        for c in sorted(L[u]):
            W[u]=c
            if (X:=go())is not None:return X
            del W[u]
        return None
    return go()

assert extension(8,{a:i for i,a in enumerate([0,1,*A['arms'][0]])}) is not None
# It contains the literal K8 on the pivot and left body.
assert k4([0,1,*A['arms'][0]])<=E
profiles=set();land={}
for q in partitions(6):
    w=dict(zip(R,q))
    a0,a1=set(q[2:4])-set(q[:2]),set(q[4:])-set(q[:2])
    expected=q[0]!=q[1] and q[2]!=q[3] and q[4]!=q[5] and len(a0)<=1 and len(a1)<=1
    X=extension(9,w)
    assert (X is not None)==expected
    if not X:continue
    assert proper(X,E,9)
    profiles.add(q)
    if len(a1)==1 and a0!=a1:
        c=next(iter(a1));terminal=10 if q[4]==c else 11
        land[q]={u for u in A['arms'][0]if extension(9,w|{u:c}) is not None}
        assert land[q]==({6,8,9} if terminal==10 else {6,7,8,9})
assert land
print('NATIVE EXACT EIGHT: 17/82, literal rotor replay, nine-colour root patterns',len(profiles),'readable',len(land))

def capacity(n):
    return 0 if n<=1 else 1 if n==2 else 3*n-6
def cut_obstruction(n,emitter):
    # Suppose x and y are separated from both pivots in their respective
    # rails. Exchange pages and ports if needed so their mate edge is on
    # x's rail. Then x,y are both in its detached side.
    V=set(range(n));S=[set(range(4,10))]
    if n==12:S.append({4,5,6,7,10,11})
    E=set.union(*(k4(B)for B in S))|{(0,1),(2,3)}
    E|={(u,v)for u,v in I.product(range(4),range(4,n))}
    if n==12:E=(E-{(emitter,9),(emitter,11)})|{(9,11)}
    EE=sorted(E)
    def cuts(must):
        pos=sorted(V-must-{0,1})
        for s in range(1<<len(pos)):
            F=must|{u for i,u in enumerate(pos)if s>>i&1}
            yield sum(1<<i for i,(a,b)in enumerate(EE)if (a in F)!=(b in F)),capacity(len(F))+capacity(n-len(F))
    checked=0
    for (a,m),(b,k)in I.product(cuts({2,3}),cuts({3})):
        if a&b:continue
        checked+=1
        assert m+k<len(E) or a.bit_count()>k or b.bit_count()>m
    return checked
assert [cut_obstruction(n,h)for n,h in ((10,-1),(12,2),(12,3))]==[3,3,6]
print('DIRECT SPLIT-RAIL ISOLATION RULE: checked both quota source shapes')

T=J['three'];H=list(map(es,T['pages']));F=H[0]|H[1]
assert not H[0]&H[1] and list(map(len,H))==[59,66]
mp={int(a):b for a,b in T['mount'].items()}
assert mp[0]==0 and mp[1]==1 and mp[4]==9
assert set(mp.values())&set(range(17))=={0,1,9}
C=[mp[u] for u in range(4,10)]
assert F==E|k4(C)|{e(a,b)for a,b in I.product([0,1,mp[2],mp[3]],C)}|{e(mp[2],mp[3])}|{tuple(f)for j,f in T['spokes']}
assert len(T['spokes'])==5
for p,r,s in zip(H,T['rot'],T['open']):
    rotating(r,p);rotating(s,p|{(0,1)})
V=list(range(T['n']));E=F
N={u:{b if u==a else a for a,b in E if u in (a,b)}for u in V}
assert extension(8,{a:i for i,a in enumerate([0,1,*A['arms'][0]])}) is not None
print('NATIVE EXACT EIGHT: 24/125, three arms, two different real support identifications')
