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

def read(p):return json.loads(Path(p).read_text())
b=read(sys.argv[1]);g=read(Path(__file__).with_name('critical-coupled.json'))
n=g['n'];k=b['n'];assert (n,k,g['status'])==(39,37,'CONTROL')
P=[set(map(tuple,p))for p in g['pages']]
B=[set(map(tuple,p))for p in b['pages']]
A=set(map(tuple,g['edges']))
assert len(g['edges'])==len(A)==211 and not P[0]&P[1] and P[0]|P[1]==A
assert list(map(len,P))==[106,105] and all(0<=u<v<n for u,v in A)
for p,r in zip(P,g['rot']):faces(n,p,r)
assert g['transfers']==[[2,6,1]] and g['added_transfer']==[[11,12],0]
for (u,v,j) in [(2,6,1),(11,12,0)]:
    B[j].remove((u,v));B[1-j].add((u,v))
assert [{e for e in p if e[1]<k}for p in P]==B
H,J=g['taps'];assert H==[0,1,2,4,6,8,10,11,12] and J==[0,3,5,7,11,12,20,21,29]
ext={(u,k+i)for i,T in enumerate([H,J])for u in T};bridge=(k,k+1)
assert A==B[0]|B[1]|ext|{bridge}
assert bridge in P[0]
def word(w,d,S):
    assert len(w)==d and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in S)
def lists(w):
    word(w,k,B[0]|B[1])
    return [set(range(9))-{w[u]for u in T}for T in (H,J)]
word(g['word9'],n,A)
assert [a==set()for a in lists(g['contrasts'][0])]==[True,False]
assert [a==set()for a in lists(g['contrasts'][1])]==[False,True]
a,c=lists(g['coincidence']);assert a==c and len(a)==1
word(g['coincidence']+list(a)+list(c),n,A-{bridge})
seen=set()
for i,entries in enumerate(g['deletion_words']):
    for u,w in entries:
        e=(u,k+i);assert e in ext and not lists(w[:k])[i]
        assert w[u]==w[k+i]
        word(w,n,A-{e});seen.add(e)
assert seen==ext
N=[{v if u==a else u for u,v in A if a in (u,v)}for a in range(n)]
def clique(S,k):
    while len(S)>=k:
        u=S.pop()
        if k==1 or clique(S&N[u],k-1):return True
    return False
assert not clique(set(range(n)),8)
from itertools import combinations
I=next(C for C in combinations(range(n),4)if all(e not in A for e in combinations(C,2)))
print('39/211 [106+105], slack 11, independent four',I,'and 19 separate edge-deletion certificates')
