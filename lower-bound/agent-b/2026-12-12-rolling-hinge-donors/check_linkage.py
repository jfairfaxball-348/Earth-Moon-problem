from itertools import combinations,product
import json
from pathlib import Path
from rotation_replay import edge,verify_pages
D=Path(__file__).parent
A=json.loads((D/'native-binary.json').read_text());P=verify_pages(A)
K=lambda X:set(combinations(sorted(X),2))
C=lambda W:{edge(a,b)for a,b in zip(W,W[1:]+W[:1])}
J=lambda X,Y:{edge(x,y) for x,y in product(X,Y)}
V=set(range(12));R=[6,7,8,9,10];u,v,p=0,6,11
F=P[0]|P[1];assert sorted(map(len,P))==[29,30]
assert F==K(range(6))|J(range(6),R)|C(R)|J({p},set(range(11))-{u,v})
a,b,c,d=R[1:];assert F&K({a,b,c,d})=={(a,b),(b,c),(c,d)}
for w0 in product(range(3),repeat=5):
    w=dict(zip(R,w0))
    if any(w[x]==w[y] for x,y in C(R)):continue
    assert ((w[a]==w[c]) and (w[b]==w[d]))==(list(w.values()).count(w[v])==1)
def path(Q,U,a,b):
    prev={a:None};todo=[a]
    for v in todo:
        if v==b:
            t=[]
            while v is not None:t.append(v);v=prev[v]
            return t[::-1]
        for x in sorted(U-prev.keys()):
            if edge(x,v) in Q:prev[x]=v;todo.append(x)
for Q in P:
    T=sorted(V-{a,b,c,d})
    for j in range(1<<len(T)):
        U={a,c}|{x for i,x in enumerate(T)if (j>>i)&1}
        x,y=path(Q,U,a,c),path(Q,V-U,b,d)
        if x and y:
            assert set(x).isdisjoint(y)
            print('disjoint branch paths:',x,y)
            break
    else:raise AssertionError('no linkage in the literal receipt')
