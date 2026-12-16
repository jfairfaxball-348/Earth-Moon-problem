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
    d=json.loads(Path(__file__).with_name('odd-quota.json').read_text())
    B,_=check(d['base_board']);verify_donor(d,B)
    E,P=check(d);Q,_=check(d['quota_source'])
    assert d['n']==37 and len(E)==204 and list(map(len,P))==[103,101] and not clique8(37,E)
    J=tuple(d['chord']);assert J==(33,34) and J in P[1] and d['transfer'] is None
    assert len(Q)==185 and B=={e for e in E if e[1]<31}
    M=list(map(set,d['singleton_taps']));assert len(M)==2 and all(len(s)==9 and s<=set(range(31))for s in M)
    assert E==Q|{J}|{(a,35+i) for i,S in enumerate(M) for a in S}
    U=[{a for a,b in Q if a<31 and b==v}for v in range(31,35)]
    assert all(len(s)==8 for s in U)
    C={(a-31,b-31)for a,b in E if 31<=a<b<35}
    e=(2,3);assert C=={(0,1),(1,2),(1,3),e}
    assert set(d['signatures'])==set(format(i,'03b')for i in range(8))
    def counts(w):
        assert len(w)==31 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in B)
        L=[set(range(9))-{w[a]for a in S}for S in U]
        def n(D):return sum(all(z[a]!=z[b]for a,b in D)for z in product(*L))
        return n(C-{e}),n(C),[9-len({w[a]for a in S})for S in M],[n(C-{f})for f in sorted(C)]
    for k,w in sorted(d['signatures'].items()):
        s,t,b,_=counts(w);assert k==''.join(str(int(not a))for a in [s,*b])==''.join(str(int(not a))for a in [t,*b])
        print('B',k,s,t,b)
    assert set(d['new_modes'])=={'00','01','10'}
    for k,w in sorted(d['new_modes'].items()):
        s,t,b,c=counts(w)
        assert (s,t,c)==(2,0,[2]*4) and k==''.join(str(int(not a))for a in b)
        print('new strict',k,s,t,b,c)

if __name__=='__main__':
    main()
