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

def verify_donor(D,host,n=41,m=197):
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
    assert seen==set(range(n))
    assert len(A)==m and A==host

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

def count(G,w):
    L=[set(range(9))-{w[u]for u in range(44)if (u,v)in G}for v in range(44,51)]
    return sum(len(set(z))==7 for z in product(*L))

def main():
    D=json.loads(Path(__file__).with_name('minimum-hall.json').read_text())
    h,a,b,c,d=[D[k]for k in ('predecessor','base','linked','minimum_three','both')]
    H,W=check(h);A,P=check(a);B,Q=check(b);C,R=check(c);E,S=check(d)
    assert [len(g)for g in (H,A,B,C,E)]==[224,267,268,270,271]
    assert [list(map(len,p))for p in (W,P,Q,R,S)]==[[113,111],[137,130],[137,131],[136,134],[136,135]]
    for g,r in [(H,h),(A,a),(B,b),(C,c),(E,d)]:assert not clique8(r['n'],g)
    verify_donor(D,{z for z in A if z[1]<41})
    assert all({e for e in p if e[1]<44}==w for p,w in zip(P,W))
    link=(43,46)
    assert Q==[P[0],P[1]|{link}] and B==A|{link}
    V=list(range(44,51));assert {z for z in A if z[0]>=44}==set(combinations(V,2))
    X={v:{u for u in range(44)if (u,v)in A}for v in V}
    deg=sorted(map(len,X.values()),reverse=True)
    assert [sum(max(0,10-r-t)for t in deg[:r])for r in range(1,8)]==[4,7,9,9,7,5,2]
    assert [v for v in V if len(X[v])<3]==[45,47]
    assert X[44]=={2,11,28} and X[48]=={16,21,28}
    assert all(edge(11,u)in H for u in X[48])
    z=b['same_tail'];assert all(z[u]!=z[v]for u,v in A)
    assert [count(y,z[:44])for y in (A,B)]==[7182,6206]
    assert count(A,h['blocked'])==4554
    J={(3,44),(3,45),(2,47)}
    assert C==A|J and not (A&J)
    assert R==[P[0]-{(2,45)},P[1]|{(2,45)}|J]
    assert S==[R[0],R[1]|{link}] and E==C|{link}
    x=c['blocked'];assert len(x)==44 and set(x)==set(range(9)) and all(x[u]!=x[v]for u,v in H)
    assert all({0,1,2}<={x[u]for u in range(44)if (u,v)in C}for v in V)
    assert [count(g,x)for g in (A,C,E)]==[2112,0,0]
    assert [count(C-{k},x)for k in ((3,44),(3,45),(2,47))]==[480,384,384]
    print('B link: 7182 -> 6206, exact check')
    print('Hall subset contact lower costs: 4,7,9,9,7,5,2; rainbow trap excludes whole-clique cost two')
    print('Native 51/270 minimum-three Hall cut: 2112 -> 0, individual deletions restore 480,384,384')
    print('B link coexists at 51/271, leaves 136+135, K8-free and exactly nine')

if __name__=='__main__':
    main()
