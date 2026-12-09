"""Replay the compact four-reference demand and the common-apex screen."""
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

B=J['board'];Q=pages(B);V=set(range(B['n']))
assert B['n']==48 and list(map(len,Q))==[126,134]
for p,r in zip(Q,B['rot']):sphere(r,p)
T=B['tile'];E=pages(T);F=set.union(*E)
r=T['apex'];x,y=T['holes'];C={0,1,2,3,4,5};H=[7,8,9,10,11];D=C|set(H)
wheel={edge(a,b)for a,b in zip(H,H[1:]+H[:1])}
assert {f for f in F if r not in f}==clique(C)|wheel|{edge(a,b)for a,b in I.product(C,H)}
assert {u for u in D if edge(r,u)not in F}=={x,y} and edge(x,y)in F
assert x in C and y in H
assert all(any(sum(u in f for f in F|{edge(r,v)})==11 for u in range(12)) for v in (x,y))
# K6 joined to the 5-cycle uses nine labels. The reference can only
# copy a class entirely inside the omitted pair. The pair is adjacent.
M=[{int(a):b for a,b in m.items()}for m in B['maps']]
A=B['core'];P0=[set(map(tuple,A[f'edges_part{i}']))for i in (1,2)]
assert not P0[0]&P0[1] and set.union(*P0)==clique(range(8))
used=set(range(8));aps=[]
for g,m in zip(B['matching'],M):
    assert set(m)==set(range(12)) and len(set(m.values()))==12
    assert set(m.values())&used==set(g) and set(m[t]for t in (x,y))==set(g)
    h=(edge(*g)in P0[1])^(edge(x,y)in E[1])
    for p,q in zip(P0,E[::-1]if h else E):p.update(edge(m[a],m[b])for a,b in q)
    used.update(m.values());aps.append(m[r])
assert P0==Q and used==V and aps==B['refs']
assert sorted(v for pair in B['matching']for v in pair)==list(range(8))
modes=set()
for ch in I.product((0,1),repeat=4):
    W={u:u for u in range(8)}
    for i,a in enumerate(ch):
        q=T['table'][str(1<<a)];assert valid(q,F,9)
        assert [int(q[r]==q[x]),int(q[r]==q[y])]==[1-a,a]
        m=M[i];p={q[u]:m[u]for u in [x,y]}
        p.update(zip(sorted(set(range(9))-set(p)),sorted(set(range(9))-set(p.values()))))
        W.update({m[u]:p[q[u]]for u in range(12)})
    assert valid(W,set.union(*Q),9)
    s=tuple(W[u]for u in aps);assert len(set(s))==4;modes.add(s)
assert len(modes)==16
print('48/260: both layers replay; four actual references always have four distinct hues; all sixteen choices extend')

# Geometry screen: the contraction of any lobe's internal tip-to-tip
# path supplies its local matching edge on that sheet. For each four
# separate lobes, inter-lobe cross tips plus those matching paths exceed
# the eight-site planar cap on one sheet.
L=set(map(tuple,sum(J['old_tip'],[])))
F0=set(map(tuple,sum(J['old_pages'],[])))
tip=lambda j:12*(j//2)+(x,y)[j%2]
assert {edge(tip(a),tip(b))for a,b in L}=={(a,b)for a,b in F0 if a//12!=b//12}
assert {edge(a//2,b//2)for a,b in L}==clique(range(5))
assert all({(a%12,b%12)for a,b in F0 if a//12==b//12==j}==F for j in range(5))
n=[]
for C in I.combinations(range(5),4):
    V={2*u+w for u in C for w in range(2)}
    K={f for f in L if set(f)<=V}|{(2*u,2*u+1)for u in C}
    n.append(len(K))
assert n==[25,26,26,21,21]
print('60/328: complete five-lobe incidence, four-lobe single-sheet minor sizes',n)
