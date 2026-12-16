"""Recompute planar rotations, nine-colouring, and literal comparison cuts."""
from itertools import product
from pathlib import Path
import json,sys

def faces(n,P,R):
    assert len(R)==n and all(len(row)==len(set(row)) for row in R)
    D={(u,v) for u,row in enumerate(R) for v in row}
    assert D=={(u,v) for a,b in P for u,v in ((a,b),(b,a))}
    todo=set(range(n))
    while todo:
        q=[min(todo)];todo.remove(q[0])
        for u in q:
            for v in R[u]:
                if v in todo:todo.remove(v);q.append(v)
        if len(q)==1:continue
        F={(u,v) for u in q for v in R[u]};m=len(F)//2;k=0
        while F:
            x,y=start=min(F);k+=1
            while (x,y) in F:
                F.remove((x,y));x,y=y,R[y][(R[y].index(x)-1)%len(R[y])]
            assert (x,y)==start
        assert len(q)-m+k==2

from itertools import combinations
root=Path(__file__).resolve().parent
def get(f):return json.loads((root/f).read_text())
def e(a,b):return tuple(sorted((a,b)))
def es(d):return set(map(tuple,d['edges']))
def check(d):
    n=d['n'];A=es(d);P=[set(map(tuple,p))for p in d['pages']]
    assert len(A)==len(d['edges']) and len(P)==len(d['rot'])==2 and not P[0]&P[1] and A==P[0]|P[1]
    assert all(0<=a<b<n for a,b in A)
    for p,r in zip(P,d['rot']):faces(n,p,r)
    proper(d['word9'],A,n,9)
    return A,P
def proper(w,A,n,k):
    assert len(w)==n and all(c in range(k)for c in w) and all(w[a]!=w[b]for a,b in A)
# K6 join C5 requires 6+3 colours. Each stage forces equal endpoints
# on both edge-deleted factors in an eight-word, but compares them.
def chain(blocks):
    K=[0,1,2,5,6,7];C=[3,8,4,9,10]
    B=set(combinations(K,2))|{e(a,b)for a in K for b in C}|{e(a,b)for a,b in zip(C,C[1:]+C[:1])}
    X=set();V=set();prev=None
    for i,(m,enter,leave) in enumerate(blocks):
        assert len(m)==len(set(m))==11
        assert bool(enter)==bool(i) and bool(leave)==(i<len(blocks)-1)
        if leave:assert tuple(leave)in B
        if enter:
            assert tuple(enter)in B
            shared=set(m)&V
            assert len(shared)==1
            Y=set(m[u]for u in enter)
            assert Y&set(prev)==shared
            X.remove(prev);X.add(e(*(Y^set(prev))))
        else:assert not(set(m)&V)
        X|={e(m[a],m[b])for a,b in B if (a,b)!=tuple(enter or [])}
        V.update(m)
        prev=e(*(m[u]for u in leave))if leave else None
    assert V==set(range(41)) and len(X)==197
    return X
src=get('donor-derivation.json');g=get('full-graft.json');d=get('graft-59.json')
A0,Q0=check(g);D,P=check(d)
l=src['left_image'];M=dict(g['map'])
assert len(l)==41 and set(l)==set(range(37))
L={e(l[a],l[b])for a,b in chain(src['left'])}
assert all(a<b for a,b in L)
R=chain(src['right']);assert sorted(M)==list(range(41)) and len(set(M.values()))==41
X=tuple(g['left_drop']);Y=tuple(g['right_drop']);assert X in L and Y in R
s=set(range(37))&set(M.values());assert s==set(g['left_seam'])=={M[u]for u in g['right_seam']} and len(s)==3
assert len(s&set(X))==len(s&{M[u]for u in Y})==1
x=next(iter(set(X)&s));y=next(u for u in Y if M[u]==x)
a=next(u for u in X if u!=x);b=next(u for u in Y if u!=y)
assert a not in s and M[b] not in s
z=e(a,M[b]);assert z==tuple(g['bridge'])
proper(g['left_deleted8'],L-{X},37,8);proper(g['right_deleted8'],R-{Y},41,8)
# Any proper colour word of the left image pulls back to its 9-chrom
# parent because the image has no loops. Thus both edited pieces
# force the respective deleted-edge equality in an eight-word.
P0=(L-{X})|{e(M[u],M[v])for u,v in R-{Y}}|{z}
assert P0<=A0 and P0==set(map(tuple,d['graph_before_peel_edges']))
assert A0-P0==set(map(tuple,d['removed_extras'])) and (len(A0),len(P0))==(378,369)
V=set(range(g['n']))
for u in d['peel']:
    assert u in V and sum(u in f for f in P0)<=7
    V.remove(u);P0={f for f in P0 if u not in f}
W=d['old_labels'];assert W==sorted(V)
m={u:i for i,u in enumerate(W)}
assert D=={e(m[u],m[v])for u,v in P0}
assert P==[{e(m[u],m[v])for u,v in q&P0}for q in Q0]
assert d['n']==59 and len(D)==292 and list(map(len,P))==[146,146]
assert min(sum(u in t for t in D)for u in range(59))==8
N=[set()for _ in range(59)]
for u,v in D:N[u].add(v);N[v].add(u)
def clique(S,k):
    S=set(S)
    while len(S)>=k:
        u=S.pop()
        if k==1 or clique(S&N[u],k-1):return True
    return False
assert not clique(range(59),8)
assert all(not clique(N[u]&N[v],7)for u,v in combinations(range(59),2)if v not in N[u])
assert len(set(d['independent']))>=4 and all(v not in N[u]for u,v in combinations(d['independent'],2))
W={tuple(f):w for f,w in d['four_deletion_lifts']}
assert set(W)=={e(m[u],m[v])for u,v in set(combinations(sorted(s),2))|{z}}
for f,w in W.items():proper(w,D-{f},59,8)
print('59/292 [146+146], exact nine by two Hajós chains and reverse degree-seven peeling.')
print('The bridge and all three seam edges individually restore eight-colourability when deleted.')
