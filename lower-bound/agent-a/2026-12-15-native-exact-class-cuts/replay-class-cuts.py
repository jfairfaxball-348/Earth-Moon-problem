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
here=Path(__file__).parent
def read(p):return json.loads(Path(p).read_text())
def check_graph(d,b,counts,k8_count,move):
    n,k=d['n'],b['n'];assert n==k+1 and d['status']=='CONTROL'
    A=set(map(tuple,d['edges']));B=set(map(tuple,b['edges']))
    P=[set(map(tuple,p))for p in d['pages']]
    assert (n,len(A),list(map(len,P)))==counts and len(A)==len(d['edges'])
    assert not P[0]&P[1] and P[0]|P[1]==A
    assert all(0<=u<v<n for u,v in A)
    for p,r in zip(P,d['rot']):faces(n,p,r)
    Q=[set(map(tuple,p))for p in b['pages']]
    if move is not None:
        u,v,j=move;Q[j].remove((u,v));Q[1-j].add((u,v))
    assert [{e for e in p if e[1]<k}for p in P]==Q
    H=d['taps'];assert len(H)==len(set(H))==9
    assert A==B|{(u,k)for u in H}
    def clique(S,z,C):
        while len(S)>=z:
            v=min(S);S.remove(v)
            if z==1:yield tuple(C+[v]);continue
            yield from clique({u for u in S if tuple(sorted((u,v)))in A},z-1,C+[v])
    K=list(clique(set(range(n)),8,[]))
    assert len(K)==k8_count
    # Every K9 or K9-minus-edge contains a K8 whose remaining ninth
    # site sees at least seven of its vertices; the converse also holds.
    for C in K:
        assert all(sum(tuple(sorted((u,v)))in A for u in C)<=6
                   for v in set(range(n))-set(C))
    def proper(w,N,E):
        assert len(w)==N and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in E)
    proper(d['word9'],n,A)
    rows=d.get('cuts') or [dict(classes=d['classes'],clique=d['clique'],old_word=d['blocked'],pair_lifts=d['single_lifts'])]
    def exact(w,I):
        c=w[I[0]]
        return [u for u in range(k)if w[u]==c]==list(I)
    for row in rows:
        T=row['classes'];r=len(T);C=row['clique'];assert r in (2,3)
        assert len(C)==9-r and all(e in B for e in combinations(C,2))
        assert all(len(set(I)&set(H))==1 for I in T)
        assert set(C).isdisjoint(set().union(*map(set,T)))
        assert set(H)==set(C)|set(H)&set().union(*map(set,T))
        w=row['old_word'];proper(w,k,B)
        assert all(exact(w,I)for I in T) and len({w[I[0]]for I in T})==r
        L=row['pair_lifts'];assert len(L)==r
        for J,y in zip(combinations(T,r-1),L):
            proper(y,n,A);assert all(exact(y,I)for I in J)
    print(counts,'K8s',len(K),'K9-minus-edge supports 0; genuine minimal class cuts',[len(z['classes'])for z in rows])
f,g=map(read,sys.argv[1:])
check_graph(read(here/'three-class-control.json'),f,(38,201,[101,100]),0,(2,6,1))
check_graph(read(here/'two-class-native.json'),g,(38,194,[96,98]),1,None)

# Co-mount a second strict receiver without any old page changes.
x=read(here/'two-class-native.json');d=read(here/'double-mixed-class.json')
n,k=d['n'],g['n'];assert (n,k)==(39,37)
A=set(map(tuple,d['edges']));X=set(map(tuple,x['edges']));B=set(map(tuple,g['edges']))
P=[set(map(tuple,p))for p in d['pages']]
assert P[0].isdisjoint(P[1]) and P[0]|P[1]==A
assert [{e for e in p if e[1]<38}for p in P]==[set(map(tuple,p))for p in x['pages']]
assert len(A)==len(d['edges'])==203 and list(map(len,P))==[99,104]
assert d['taps'][0]==x['taps'] and A==X|{(u,38)for u in d['taps'][1]}
for p,z in zip(P,d['rot']):faces(n,p,z)
def proper(w,n,A):
    assert len(w)==n and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in A)
def exact(w,I):return [v for v in range(k)if w[v]==w[I[0]]]==list(I)
proper(d['word9'],n,A)
for i,q in enumerate(d['cuts']):
    C=q['clique'];T=q['classes'];H=d['taps'][i];r=i+2
    assert len(T)==r and len(C)==9-r
    assert C==d['cliques'][i] and all(e in B for e in combinations(C,2))
    assert all(len(set(I)&set(H))==1 and set(I).isdisjoint(C)for I in T)
    assert set(H)==set(C)|set(H)&set().union(*map(set,T))
    w=q['old_word'];proper(w,k,B);assert all(exact(w,I)for I in T)
    assert len({w[u]for u in H})==9
    assert len({w[u]for u in d['taps'][1-i]})<9
    for J,y in zip(combinations(T,r-1),q['lifts']):
        proper(y,n,A);assert all(exact(y,I)for I in J)
def k8s(S,z,C):
    while len(S)>=z:
        v=min(S);S.remove(v)
        if z==1:yield tuple(C+[v]);continue
        yield from k8s({u for u in S if tuple(sorted((u,v)))in A},z-1,C+[v])
K=list(k8s(set(range(n)),8,[]))
for C in K:
    assert all(sum(tuple(sorted((u,v)))in A for u in C)<=6
               for v in set(range(n))-set(C))
print('39/203 [99+104]; two incomparable exact joint cuts on the same donor, K8s',len(K),'K9-minus-edge supports 0')
