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

def count(E,w):
    from functools import lru_cache
    L={v:set(range(9))-{w[u]for u in range(41)if(u,v)in E}for v in range(41,51)}
    @lru_cache(None)
    def f(i,S,c):
        if i==51:return 1
        return sum(f(i+1,S|(1<<t),c)for t in L[i]if not S>>t&1 and (i!=46 or t!=c or (43,46)not in E))
    return sum(f(44,0,t[2])for t in product(*(L[i]for i in (41,42,43)))if len(set(t))==3)

def main():
    D=json.loads(Path(__file__).with_name('active-link.json').read_text())
    a,b=D['base'],D['extension'];A,P=check(a);E,Q=check(b)
    l=(43,46);e=(8,45)
    assert len(A)==272 and len(E)==273 and list(map(len,P))==[136,136] and list(map(len,Q))==[136,137]
    assert E==A|{e} and Q==[P[0],P[1]|{e}]
    assert not clique8(51,E)
    H={u for u in A if u[1]<41};verify_donor(D,H)
    assert {u for u in A if u[0]>=41}==set(combinations(range(41,44),2))|{l}|set(combinations(range(44,51),2))
    K={v:{u for u in range(41)if (u,v)in A}for v in range(44,51)}
    assert K[45]=={2,3,15} and K[47]=={2,3,16,28} and K[48]=={16,21,28}
    assert K[46]>={15,16,21} and (15,16)in H
    deg=sorted([len(K[v])+(v==46)for v in K],reverse=True)
    assert all(deg[r-1]<10-r for r in range(1,7))
    _,_=check(D['prior'])
    test=[D['prior']['blocked'][:41],D['B_word'],b['blocked']]
    for w in test:assert len(w)==41 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in H)
    s=D['B_before'];assert len(s)==51 and s[:41]==D['B_word'] and all(s[u]!=s[v]for u,v in A-{(3,47)})
    assert [[count(A,w),count(A-{(2,47)},w),count(A-{(3,47)},w)]for w in test[:2]]==[[0,1152,0],[0,0,7296]]
    w=test[-1]
    vals=[count(G,w)for G in (E-{e,l},E-{e},E-{l},E)]
    assert vals==[1584,576,1008,0]
    print('B donor projections replayed: arm deletions 1152 and 7296 respectively')
    print('No pre-existing link-only Hall obstruction, by the three exact palette tap sets')
    print('51/273 [136+137] exact nine; joint cut counts neither/link only/tap only/both:',vals)

if __name__=='__main__':
    main()
