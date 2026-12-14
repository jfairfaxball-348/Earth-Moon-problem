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
    d=json.loads(Path(__file__).with_name('double-quota.json').read_text())
    A,P=check(d['base']);verify_donor(d,A)
    H,Q=check(d);_,pre=check(d['parent185'])
    assert d['n']==36 and len(H)==194 and list(map(len,Q))==[99,95]
    assert all(p<=q for p,q in zip(pre,Q)) and sum(map(len,pre))==185
    assert not clique8(36,H)
    m=d['n']-31;S=d['sets']
    assert len(S)==m and all(len(q)==len(set(q))==8 and set(q)<=set(range(31)) for q in S)
    C={(a-31,b-31)for a,b in H if a>=31}
    assert C=={(0,1),(1,2),(1,3),(2,4)}
    assert H==A|{(u,31+i)for i,J in enumerate(S) for u in J}|{(31+a,31+b)for a,b in C}
    w=d['blocked'];assert len(w)==31 and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in A)
    L=[set(range(9))-{w[u]for u in T} for T in S]
    labels={e:next(iter(L[e[0]]&L[e[1]])) for e in C}
    assert all(len(L[a]&L[b])==1 for a,b in C)
    assert all(L[v]=={labels[e] for e in C if v in e} and len(L[v])==sum(v in e for e in C) for v in range(m))
    def count(Z):return sum(all(w[a]!=w[b]for a,b in Z)for w in product(*L))
    assert count(C)==0 and all(count(C-{e})==1 for e in C)
    print('36/194, planar 99+95, K8-free, exact nine; saved board word has extensions 0, each one-comparison deletion 1')
    print('Tree edge labels:',sorted(labels.items()))

if __name__=='__main__':
    main()
