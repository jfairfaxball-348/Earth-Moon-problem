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
    assert seen==set(range(41))
    assert len(A)==197 and A==host

def clique8(n,E):
    N=[set()for _ in range(n)]
    for a,b in E:N[a].add(b);N[b].add(a)
    def clique(S,k):
        while len(S)>=k:
            a=min(S);S.remove(a)
            if k==1 or clique(S&N[a],k-1):return True
        return False
    return clique(set(range(n)),8)

def face_sets(rot):
    seen={(u,v)for u,row in enumerate(rot)for v in row}
    while seen:
        u,v=start=min(seen);F=set()
        while (u,v)in seen:
            seen.remove((u,v));F.add(u)
            u,v=v,rot[v][rot[v].index(u)-1]
        assert (u,v)==start
        yield F

def main():
    D=json.loads(Path(__file__).with_name('cross-factor-controls.json').read_text())
    d,p,t=[D[k]for k in ['donor','pair','triangle']]
    B,Q=check(d);E,P=check(p);H,R=check(t);verify_donor(D,B)
    assert [x['n'] for x in (d,p,t)]==[41,43,44] and [len(B),len(E),len(H)]==[197,214,224]
    assert list(map(len,Q))==[98,99] and list(map(len,P))==[108,106] and list(map(len,R))==[113,111]
    assert all(q<=p<=r for q,p,r in zip(Q,P,R))
    assert not clique8(44,H)
    for g,X in [(p,E),(t,H)]:
        S=list(map(set,g['taps']));m=g['n']-41
        assert len(S)==m and all(len(s)==8 and min(s)<31<=max(s)<41 for s in S)
        C=set(combinations(range(m),2))
        assert X==B|{(a,41+i)for i,s in enumerate(S)for a in s}|{(41+a,41+b)for a,b in C}
        w=g['blocked'];assert len(w)==41 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in B)
        L=[set(range(9))-{w[a]for a in s}for s in S]
        assert all(l==L[0]for l in L) and len(L[0])==m-1
        def count(C):return sum(all(v[a]!=v[b]for a,b in C)for v in product(*L))
        assert count(C)==0 and all(count(C-{e})==(1 if m==2 else 2) for e in C)
        if m==3:
            assert p['taps']==g['taps'][:2] and count({(0,1)})==4
            assert sum(a!=b for a,b in product(*L[:2]))==2
        print(g['n'],len(X),list(map(len,P if m==2 else R)),'exact nine; common list',L[0])
    print('Four-factor donor certified; both controls preserve all old pages.')

if __name__=='__main__':
    main()
