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

def colours(G,w,start,stop):
    K=[set(range(9))-{w[a]for a in range(start)if (a,v)in G}for v in range(start,stop)]
    O=[set()for _ in K]
    def dfs(z,S):
        if len(z)==len(K):
            for i,c in enumerate(z):O[i].add(c)
            return 1
        return sum(dfs(z+[c],S|{c})for c in K[len(z)]-S)
    m=dfs([],set())
    return m,K,O

def main():
    D=json.loads(Path(__file__).with_name('hall-relay.json').read_text())
    aa,b,d,g,q=[D[k] for k in ('annulus','third_tap','donor','union','reader')]
    A,P=check(aa);E,Q=check(b);H,R=check(d);G,S=check(g);V,T=check(q)
    assert [len(x)for x in (A,E,H,G,V)]==[194,197,197,246,255]
    assert [list(map(len,z))for z in (P,Q,R,S,T)]==[[99,95],[99,98],[98,99],[124,122],[128,127]]
    assert all(not clique8(x['n'],z)for x,z in ((aa,A),(b,E),(g,G),(q,V)))
    verify_donor(D,H)
    oldB={e for e in E if e[1]<31}
    assert len(oldB)==148 and oldB=={e for e in H if e[1]<31}|{(21,22)}
    J=oldB
    M0=[row[:] for row in D['donor_blocks'][:3]];M0[-1][2]=None
    verify_donor(dict(donor_blocks=M0),J,31,148)
    clique={0,1,2,5,6,7};cycle=[3,8,4,9,10]
    B0=set(combinations(sorted(clique),2))|{edge(x,y)for x in clique for y in cycle}|{edge(x,y)for x,y in zip(cycle,cycle[1:]+cycle[:1])}
    M,ent,lei=D['donor_blocks'][2];U,ent4,_=D['donor_blocks'][3]
    s={M[v]for v in lei};t={U[v]for v in ent4};assert len(s&t)==1
    cut=edge(*((s|t)-(s&t)))
    assert {e for e in H if e[1]>=31}=={edge(U[a],U[b])for a,b in B0 if [a,b]!=ent4}|{cut}
    assert {(i,j)for i,j in E if i>=31}==set(combinations(range(31,38),2))
    Z={(0,37),(3,34),(17,32)}
    assert E==A|Z and Q[0]==(P[0]-{(2,15)})|{(17,32)} and Q[1]==P[1]|{(2,15),(0,37),(3,34)}
    w=b['blocked'];assert len(w)==31 and all(w[u]!=w[v]for u,v in J)
    assert colours(A,w,31,38)[0]==1752 and colours(E,w,31,38)[0]==0
    assert all(colours(E-{e},w,31,38)[0]==312 for e in Z)
    def up(u):return u if u<31 else u+10
    assert G==H|{(up(u),up(v))for u,v in E if (u,v)!=(21,22)}
    assert [p|{(up(u),up(v))for u,v in r if (u,v)!=(21,22)} for p,r in zip(S,Q)]==S
    assert [(R[0]&S[1])|(R[1]&S[0])][0]=={(2,15),(11,15),(11,26)}
    assert all(s<=t for s,t in zip(S,T))
    tip=q['clique_tip'];assert tip==42
    taps=q['taps'];assert len(taps)==len(set(taps))==8 and min(taps)<31<=max(taps)<41
    assert V==G|{(u,48)for u in taps}|{(tip,48)}
    w=q['blocked'];assert len(w)==41 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in H|{(21,22)})
    m,L,O=colours(G,w,41,48)
    assert m==q['extensions_before']==192 and O[tip-41]=={8}
    assert all(l<=set(range(6))for i,l in enumerate(L)if i!=tip-41) and L[tip-41]&{6,7,8}=={8}
    assert set(range(9))-{w[u]for u in taps}=={8}
    print('B 194→197 Hall control independently replayed: 1752→0; each removal 312')
    print('48/246 four-factor plus K7, then 49/255 [128+127] with real Hall relay: 192→0')

if __name__=='__main__':
    main()
