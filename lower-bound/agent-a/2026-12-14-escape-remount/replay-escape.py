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
    import sys
    D=json.loads(Path(__file__).with_name('escape-comparison.json').read_text())
    a,b=D['remount'],D['escape']; A,P=check(a);B,Q=check(b)
    CH=json.loads(Path(__file__).with_name('remount-charts.json').read_text())
    assert len(A)==205 and len(B)==204 and list(map(len,P))==[104,101] and list(map(len,Q))==[103,101]
    assert not clique8(37,A) and not clique8(37,B)
    H={e for e in A if e[1]<31};verify_donor(D,H);assert {e for e in B if e[1]<31}==H
    assert b['old_root']==34 and b['transfer'] is None
    M={u:i for i,u in enumerate(b['old_labels'])};assert set(M)==set(range(37))-{34}
    for a0,b0 in zip(P,Q):assert {tuple(sorted((M[u],M[v])))for u,v in a0 if u in M and v in M}=={e for e in b0 if 36 not in e}
    q=[D['B_word'][u]for u in b['old_labels']];assert q==b['blocked']
    assert all(q[u]!=q[v]for u,v in B if v<36)
    assert len({q[u]for u in b['support']})==9 and {u for u,v in B if v==36}==set(b['support'])
    def n(E,w):
        assert len(w)==31 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in H)
        L=[set(range(9))-{w[u]for u in range(31) if (u,v)in E}for v in range(31,37)]
        C={(u-31,v-31)for u,v in E if u>=31}
        return sum(all(z[u]!=z[v]for u,v in C)for z in product(*L))
    maps={k:[n(A,w),n(B,w)] for k,w in D['comparison'].items()}
    assert maps=={'A':[0,2],'new':[2,0],'both':[0,0]}
    assert [n(A,q[:31]),n(B,q[:31])]==[180,152]
    print('Extension counts A vs changed: ',maps,'; B board prefix [180,152]')
    U=set(map(tuple,a['union']));w=a['word9'];assert len(U)==11 and not U&A and all(w[u]!=w[v]for u,v in U)
    C={tuple(map(tuple,d['flip'])):d['rot'] for d in CH}
    assert len(C)==len(CH)==24 and [sum(len(k)==i for k in C)for i in range(3)]==[1,6,17]
    M=set()
    for E,R in C.items():
        p=[s^set(E)for s in P];assert set(E)<=A
        for x,y in zip(p,R):faces(37,x,y)
        for S,T in product(*[list(face_sets(r)) for r in R]):
            assert len({w[u]for u in S|T})<=7
            if len(S|T)>=8:M.add(tuple(sorted(S|T)))
    assert len(M)==74
    print('Verified 24 archived charts, 74 large face unions and one common word.')
    if '--full' not in sys.argv:return
    try:
        from plain_planarity import check as check_plan
        def planar(E):return check_plan(37,E)
    except ImportError:
        import networkx as nx
        def planar(E):return nx.check_planarity(nx.Graph(sorted(E)))[0]
    actual=set();U0=set();J=set(combinations(range(37),2))-A
    for k in range(3):
        for es in combinations(sorted(A),k):
            p=[s^set(es)for s in P]
            if any(len(s)>105 or (s-P[j] and not planar(s))for j,s in enumerate(p)):continue
            actual.add(es)
            assert es in C
            for e in J-U0:
                if any(len(s)<105 and planar(s|{e})for s in p):U0.add(e)
    assert actual==set(C) and U0==U
    print('Verified all 21,116 transfer masks and 11 drawable old chords.')

if __name__=='__main__':
    main()
