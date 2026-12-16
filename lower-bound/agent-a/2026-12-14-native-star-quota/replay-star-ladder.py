"""Replay the Hajós donor, spherical rotations and strict leaf comparisons."""
import json
from pathlib import Path
from itertools import combinations,product

def edge(a,b):return tuple(sorted((a,b)))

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


def check(d):
    n=d['n'];E=set(map(tuple,d['edges']));P=[set(map(tuple,p))for p in d['pages']]
    assert len(E)==len(d['edges']) and d['status']=='CONTROL' and all(0<=a<b<n for a,b in E)
    assert len(P)==len(d['rot'])==2 and not P[0]&P[1] and P[0]|P[1]==E
    for p,r in zip(P,d['rot']):faces(n,p,r)
    w=d['word9'];assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
    return E,P

def verify_donor(D,host):
    # K6 joined to C5 requires 6+3 colours. For the Hajós join,
    # each deleted-edge endpoint pair would have to agree in an 8-word,
    # contradicting the new bridge. Relabels identify only the two roots.
    clique={0,1,2,5,6,7}
    cycle=[3,8,4,9,10]
    B=set(combinations(sorted(clique),2))|{edge(x,y)for x in clique for y in cycle}|{edge(x,y)for x,y in zip(cycle,cycle[1:]+cycle[:1])}
    A=set();seen=set();outmark=None
    for i,(M,enter,leave) in enumerate(D['donor_blocks']):
        assert len(M)==len(set(M))==11
        assert bool(enter)==bool(i) and bool(leave)==(i<len(D['donor_blocks'])-1)
        if leave:assert set(leave)<=clique
        if enter:
            assert set(enter)<=clique and not (set(enter)&set(leave or []))
            old=set(M)&seen
            assert len(old)==1
            X={M[q]for q in enter};Y=set(outmark)
            assert X&Y==old and len(X|Y)==3 and edge(*outmark) in A
            A.remove(edge(*outmark));A.add(edge(*((X|Y)-old)))
        else:assert not set(M)&seen
        A|={edge(M[a],M[b])for a,b in B if [a,b]!=enter}
        seen|=set(M);outmark=[M[q]for q in leave] if leave else None
    assert seen==set(range(31))
    assert len(A)==148 and A==set(map(tuple,D['declared_donor_edges'])) and A<=host

def clique8(n,E):
    N=[set()for _ in range(n)]
    for a,b in E:N[a].add(b);N[b].add(a)
    def clique(S,k):
        while len(S)>=k:
            a=min(S);S.remove(a)
            if k==1 or clique(S&N[a],k-1):return True
        return False
    return clique(set(range(n)),8)

def face_supports(r):
    pending={(u,v)for u,L in enumerate(r)for v in L}
    while pending:
        a,b=start=min(pending);S=set()
        while (a,b) in pending:
            pending.remove((a,b));S.add(a)
            a,b=b,r[b][r[b].index(a)-1]
        assert (a,b)==start
        yield S

def main():
    D=json.loads(Path(__file__).with_name('native-star-ladder.json').read_text())
    E,P=check(D['base']);assert len(E)==150;verify_donor(D,E)
    for j,d in enumerate(D['stages']):
        Q,R=check(d);n=d['n'];w=d['blocked'];m=n-31
        assert m==j+3 and len(d['sets'])==m and all(len(s)==len(set(s))==8 and min(s)>=0 and max(s)<31 for s in d['sets'])
        assert not clique8(n,Q) and all(q<=r for q,r in zip(P,R))
        C={(1,i)for i in range(m)if i>1}|{(0,1)}
        assert Q==E|{(a,31+i)for i,S in enumerate(d['sets'])for a in S}|{(a+31,b+31)for a,b in C}
        assert len(w)==31 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)
        L=[set(range(9))-{w[a]for a in s}for s in d['sets']]
        roles=[0]+list(range(2,m))
        assert all(len(L[i])==1 for i in roles) and set().union(*(L[i]for i in roles))==L[1] and len(L[1])==m-1
        def count(Z):return sum(all(x[a]!=x[b]for a,b in Z)for x in product(*L))
        assert not count(C) and all(count(C-{z})==1 for z in C)
        assert len(Q)==(176,185,194)[j] and tuple(map(len,R))==[(91,85),(95,90),(99,95)][j]
        print(n,len(Q),list(map(len,R)),'degrees',sorted(sum(i in a for a in Q)for i in range(31,n)),'nine-chromatic, comparisons indispensable for saved word')
        if j:
            assert oldE<=Q
            changes=(oldP[0]&R[1])|(oldP[1]&R[0])
            assert changes==({(11,32)}if j==2 else set())
        oldE,oldP=Q,R
    # A fifth attached leaf needs 32 plus eight old neighbours. Any new
    # site in a fixed pair of connected drawings uses one face on each.
    for r in d['rot']:
        reached={0};todo=[0]
        for a in todo:
            for b in r[a]:
                if b not in reached:reached.add(b);todo.append(b)
        assert len(reached)==d['n']
    cap=max(len((A|B)&set(range(31))) for A,B in product(*map(face_supports,d['rot'])) if 32 in A|B)
    assert cap==7
    print('four-leaf chart: faces meeting the pivot expose at most seven old contacts')
if __name__=='__main__':main()
