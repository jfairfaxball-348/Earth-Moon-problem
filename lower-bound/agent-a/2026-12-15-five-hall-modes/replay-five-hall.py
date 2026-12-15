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
    D=json.loads(Path(__file__).with_name('five-hall.json').read_text())
    t,a,b,f=(D[k]for k in ('base','A','B','fused'))
    O,P=check(t);A,X=check(a);B,Y=check(b);G,Z=check(f)
    g=(8,45);k=(3,49);l=(43,46)
    assert [len(s)for s in (O,A,B,G)]==[272,273,273,274]
    assert A==O|{g} and B==O|{k} and G==A|B and Z==[P[0],P[1]|{g,k}]
    assert X==[P[0],P[1]|{g}] and Y==[P[0],P[1]|{k}] and list(map(len,Z))==[136,138]
    assert all(not clique8(51,s)for s in (O,A,B,G))
    H={e for e in O if e[1]<41};verify_donor(D,H)
    assert {z for z in G if z[0]>=41}==set(combinations(range(41,44),2))|set(combinations(range(44,51),2))|{l}
    T={v:{u for u in range(41)if(u,v)in G}for v in range(41,51)}
    assert [T[v]for v in range(44,51)]==[{2,3,11,28},{2,3,8,15},{11,15,16,21,24},{2,3,16,28},{16,21,28},{3,5,16,20},{2,5,9,28}]
    assert {(2,3),(3,5),(5,8),(11,16)}<=H
    deg=sorted([len(T[v])+(v==46)for v in range(44,51)],reverse=True)
    assert all(deg[r-1]<10-r for r in range(1,6)) and deg[5]==4 and deg[6]==3
    assert all(len(T[v])+(v==46)>=4 for v in (44,45,46,47,49,50))
    def mode(w):
        assert len(w)==41 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in H)
        def hues(S):return {w[v]for v in S}
        T3=[set(range(9))-hues(T[v])for v in (41,42,43)]
        U={z[-1]for z in product(*T3)if len(set(z))==3}
        if not U:return 'triangle'
        P=hues(T[48]);L=hues(T[46])
        if len(P)!=3 or any(not P<=hues(T[v])for v in (44,45,47,49,50)):return 'accept'
        if any(not P<=L|{c}for c in U):return 'accept'
        h,=P-hues({16,28})
        v=2 if w[2]==h else 3
        assert w[v]==h
        return str(v)+str(int(not P<=hues({5,16,20})))+str(int(not P<=L))
    C=D['modes'];assert set(C)=={'200','201','300','310','311'}
    for l0,w in C.items():
        assert mode(w)==l0 and count(G,w)==0
    assert mode(f['word9'][:41])=='accept'
    w=C['311'];assert [count(s,w)for s in (O,B,A,G,G-{l})]==[1188,360,360,0,624]
    W=D['old_B_words'];assert [[count(s,w)for s in (O,B,B-{(2,47)},B-{(3,47)},B-{k})]for w in W]==[[0,0,1152,0,0],[0,0,0,7968,0],[13248,0,0,11250,13248]]
    print('B independent projection check: 13248 -> 0, plus its two old branch counts.')
    print('51/274 [136+138], exact nine; five realised disjoint Hall modes:',sorted(C))
    print('Combined-only mode 311: 1188 / 360 / 360 / 0; without the bridge 624.')

if __name__=='__main__':
    main()
