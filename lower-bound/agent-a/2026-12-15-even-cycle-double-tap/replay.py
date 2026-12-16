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
B=get('graft-59.json');A,AP=check(B)
d=get('square.json');h=get('dual-square.json')
D,DP=check(d);H,HP=check(h)
assert d['status']==h['status']=='CONTROL'
assert (len(D),len(H))==(325,326) and d['n']==h['n']==63
assert all(p<=q<=r for p,q,r in zip(AP,DP,HP))
T={(59,60),(60,61),(61,62),(59,62)}
assert {e for e in H if min(e)>=59}==T
a,b,j=h['added'];assert (a,b)==(18,61) and j==0 and HP[j]-DP[j]=={(a,b)} and HP[1-j]==DP[1-j]
S=set(map(tuple,h['competing_taps']));assert S=={(1,59),(18,61)}
for z,F in ((d,D),(h,H)):
    for v in range(59,63):
        N={a if b==v else b for a,b in F if v in (a,b)}
        assert len(N)==9+int(v==59 or z is h and v==61)
        assert all(any(e(a,b) not in F for a,b in combinations(C,2))for C in combinations(N,7))
def lists(F,w):
    proper(w,A,59,9)
    return [set(range(9))-{w[a]for a,b in F if b==v and a<59}for v in range(59,63)]
def extend(F,w):
    L=lists(F,w)
    for p in product(*map(sorted,L)):
        if all(p[a-59]!=p[b-59]for a,b in F if a>=59):
            p=w+list(p);proper(p,F,63,9);return p[59:]
    return None
w=d['blocked_parent'];L=lists(D,w)
assert L==[{1},{0,1},{0,2},{1,2}] and extend(D,w) is None
assert all(extend(D-{f},w)for f in T)
print('translating square:',list(map(sorted,L)),[extend(D-{f},w)for f in sorted(T)])
w=h['blocked_parent']
assert lists(H,w)==[{7},{0,7},{0},{0,7}] and extend(H,w) is None
for f in sorted(S):
    q=extend(H-{f},w)
    assert q
    print('remove',f,'->',q)
