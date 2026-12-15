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

from itertools import combinations,product
def read(p):return json.loads(Path(p).read_text())
old=read(sys.argv[1]);case=read(Path(__file__).with_name('singleton-regeneration.json'))
B=set(map(tuple,old['edges']));k=37
g,h=case['start'],case['control']
def edge(g):return set(map(tuple,g['edges']))
def word(w,n,E):
    assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
P,Q=([set(map(tuple,p))for p in d['pages']]for d in (g,h))
assert g['n']==h['n']==39 and len(edge(g))==211 and len(edge(h))==215
for d,R,E0 in [(g,P,edge(g)),(h,Q,edge(h))]:
    assert R[0].isdisjoint(R[1]) and R[0]|R[1]==E0 and all(0<=a<b<39 for a,b in E0)
    for q,r in zip(R,d['rot']):faces(39,q,r)
    word(d['word9'],39,E0)
    N=[{v if u==a else u for u,v in E0 if a in (u,v)}for a in range(39)]
    def cl(S,k):
        while len(S)>=k:
            a=S.pop()
            if k==1 or cl(S&N[a],k-1):return True
        return False
    assert not cl(set(range(39)),8)
assert {e for e in edge(g)if e[1]<k}==B
assert Q[0]==P[0]|{(25,33)} and Q[1]==P[1]|{(24,32),(15,32),(5,15)}
assert list(map(len,Q))==[105,110]
def lift(w,E):
    if any(w[u]==w[v]for u,v in E if v<k):return False
    L=[set(range(9))-{w[u]for u,v in E if v==a and u<k}for a in (37,38)]
    return any(a!=b or (37,38)not in E for a,b in product(*L))
for v,(a,b) in enumerate(zip(case['oldwords'],case['newwords'])):
    w=list(map(int,a));y=list(map(int,b))
    word(w,k,B);word(y,39,edge(h))
    assert [i for i,u in enumerate(w)if u==8]==[v]
    assert [i for i,u in enumerate(y[:k])if u==8]==[v]
assert len(case['oldwords'])==len(case['newwords'])==37
R=[v for v,w in enumerate(case['oldwords'])if lift(list(map(int,w)),edge(g))]
S=[v for v,w in enumerate(case['oldwords'])if lift(list(map(int,w)),edge(h))]
assert len(R)==28 and len(S)==12 and set(S)<=set(R)
assert len(set(R)-set(S))==16
print('39/211 → 39/215 [105+110]; frozen-bank rejection 9 → 25; all 37 singleton classes still extend.')
# Every old hue-eight class is independent. Retain a complete class as
# a single label set, and try each of its sites as the singleton-template
# root. Recolour exactly that set to hue eight. Old-site edges remain
# proper by construction; the short exterior is retested on each word.
def independent(A):
    def go(V,I):
        if I:yield I
        while V:
            a=min(V);V.remove(a)
            yield from go({b for b in V if (a,b)not in A},I+(a,))
    return go(set(range(37)),())
E1=edge(h);old_edges={e for e in E1 if e[1]<37}
W=[list(map(int,s))for s in case['newwords']]
counts={}
for I in independent(old_edges):
    for v in I:
        w=W[v][:37]
        for u in I:w[u]=8
        if lift(w,E1):break
    else:raise AssertionError(I)
    counts[len(I)]=counts.get(len(I),0)+1
assert counts=={1:37,2:470,3:2619,4:6405,5:6496,6:2973,7:612,8:45}
num=sum(1 for _ in independent(B))
assert num==20234 and num-sum(counts.values())==577
print('All',sum(counts.values()),'nonempty independent sets lift as a complete old colour class; before four literal chords:',num)
