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
    D=json.loads(Path(__file__).with_name('hall-or.json').read_text())
    d=[D[k]for k in ('base','mode_two','mode_three','combined','linked')]
    AA,PP=zip(*(check(x)for x in d))
    A,B,C,U,Z=AA;P,Q,R,S,T=PP
    assert [len(x)for x in AA]==[267,270,270,271,272]
    assert [list(map(len,p))for p in PP]==[[137,130],[136,134],[136,134],[136,135],[136,136]]
    assert all(not clique8(51,x)for x in AA)
    verify_donor(D,{z for z in A if z[1]<41})
    e=(2,47);f=(3,47);l=(43,46)
    assert B==A|{(3,44),(3,45),e} and C==A|{(3,44),(3,45),f}
    assert U==B|C and Z==U|{l}
    assert S==[Q[0],Q[1]|{f}] and T==[S[0],S[1]|{l}]
    H={e for e in A if e[1]<44};assert (2,3)in H and all({e for e in X if e[1]<44}==H for X in AA)
    K={a:{u for u in range(44)if (u,a)in U}for a in range(44,51)}
    assert K[47]=={2,3,16,28} and K[48]=={16,21,28} and K[49]=={5,16,20}
    assert all({e for e in E0 if e[0]>=44}==set(combinations(range(44,51),2))for E0 in AA)
    # No sub-clique can have enough taps to violate Hall, even in the union.
    deg=sorted(map(len,K.values()),reverse=True)
    assert all(deg[r-1]<10-r for r in range(1,7))
    for x,expect in zip((d[1]['blocked'],d[2]['blocked']),([2112,0,384,0],[1248,384,0,0])):
        assert len(x)==44 and set(x)==set(range(9)) and all(x[u]!=x[v]for u,v in H)
        assert [count(y,x)for y in AA[:4]]==expect
    print('B original / branch 2 / branch 3 / union: [2112,0,384,0], [1248,384,0,0]')
    print('Global exact disjoint OR on the unchanged board, via proper-subset floor and the 48/49 triples.')
    print('51/271 union and 51/272 with B link: K8-free, explicit planarity, exact nine')

if __name__=='__main__':
    main()
