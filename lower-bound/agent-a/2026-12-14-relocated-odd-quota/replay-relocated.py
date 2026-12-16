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

def main():
    d=json.loads(Path(__file__).with_name('relocated.json').read_text())
    old=d['predecessor'];relay=d['relay']
    E,P=check(d);O,Q=check(old);R,T=check(relay)
    assert d['n']==old['n']==relay['n']==37
    assert len(E)==len(O)==205 and len(R)==204 and list(map(len,P))==list(map(len,Q))==[104,101]
    assert list(map(len,T))==[104,100] and O==R|{(33,34)} and Q==[T[0],T[1]|{(33,34)}]
    assert all(not clique8(37,X)for X in (E,O,R))
    B={e for e in E if e[1]<31};verify_donor(d,B)
    assert all({e for e in p if e[1]<36}=={e for e in q if e[1]<36}for p,q in zip(P,Q))
    assert [q-p for p,q in zip(P,Q)]==[{(13,36),(17,36),(18,36),(5,36)},{(26,36)}]
    assert [p-q for p,q in zip(P,Q)]==[{(24,36),(30,36),(26,36),(32,36)},{(17,36)}]
    def ext(G,w):
        assert len(w)==31 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in B)
        L=[set(range(9))-{w[a]for a in range(31)if (a,v)in G}for v in range(31,37)]
        C={(a-31,b-31)for a,b in G if a>=31}
        def n(F):return sum(all(z[a]!=z[b]for a,b in F)for z in product(*L))
        return L,n(C),[n(C-{e})for e in sorted(C)]
    w=old['blocked'];L,m,c=ext(O,w)
    assert L==[{2},{0,1,2},{0,1,2},{0,1},{2},{0,4,5}] and m==0 and c==[6]*5
    assert ext(R,w)[1]==6 and ext(O-{(33,35)},w)[1]==6
    assert ext(E,w)[1]==0
    w=d['blocked'];L,m,c=ext(E,w)
    assert L==[{0},{0,5,7,8},{4,7,8},{7,8},{4},{5}] and m==0 and c==[2]*6
    assert ext(O,w)[1]==6
    print('B 37/205: 6 extensions after each deletion on its strict word.')
    print('Relocated 37/205: 0 extensions on new word vs B 6, and all six single deletions restore exactly 2.')
    print('Both 104+101 planar, both K8-free and exact nine.')

if __name__=='__main__':
    main()
