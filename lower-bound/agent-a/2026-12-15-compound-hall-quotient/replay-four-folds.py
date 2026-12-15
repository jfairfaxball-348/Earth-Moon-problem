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

def quotient(P,n,F):
    m={v:u for u,v in F};M={u:i for i,u in enumerate(x for x in range(n)if x not in m)}
    map0=[M[m.get(u,u)]for u in range(n)]
    Q=[{edge(map0[u],map0[v])for u,v in p}for p in P]
    assert all(u<v for p in Q for u,v in p)
    return map0,Q

def patches(A,F,w):
    U=sorted({a for s in F for a in s})
    assert all(w[u]!=w[v]for u,v in A if u not in U and v not in U)
    L=[set(range(9))-{w[u]for u in range(len(w))if u not in U and edge(u,v)in A}for v in U]
    def c(J):
        return sum(all(x[U.index(a)]!=x[U.index(b)]for a,b in A if a in U and b in U)and all(x[U.index(a)]==x[U.index(b)]for a,b in J)for x in product(*L))
    return L,[c(J)for J in ([],F[:1],F[1:],F)]

def main():
    D=json.loads(Path(__file__).with_name('four-folds.json').read_text())
    src=B0=D['parent'];a=D['B'];w=D['new'];S0=D['stages']
    E,P=check(src);A,Q=check(a);H,R=check(w)
    verify_donor(dict(donor_blocks=a['donor_blocks']),{e for e in E if e[1]<41})
    assert (len(E),len(A),len(H))==(255,237,232)
    assert (src['n'],a['n'],w['n'])==(49,47,45) and list(map(len,Q))==[112,125] and list(map(len,R))==[113,119]
    F=a['folds'];assert F==[[11,23],[21,35]]
    for folds,stage in [(F,a),([F[0]],a['single'][0]),([F[1]],a['single'][1])]:
        m,p=quotient(P,49,folds);p[stage.get('duplicate_removed_from',stage.get('remove_from'))]-=p[0]&p[1]
        S=[set(map(tuple,q))for q in stage['pages']]
        assert S==p and (len(p[0]|p[1])==237 if len(folds)==2 else len(p[0]|p[1])==246)
        for x,y in zip(S,stage['rot']):faces(49-len(folds),x,y)
    assert quotient(P,49,F)[0]==a['label_map'] and not clique8(47,A)
    r,t=a['joint_words'];U={a for p in F for a in p}
    assert all(r[i]==t[i]for i in range(49)if i not in U)
    assert patches(E,F,r)[1]==[5,1,1,0]
    J=w['pairs'];assert J==[[23,30],[27,32]]
    assert {e for e in A if set(e)<={23,27,30,32}}=={(23,27),(30,32)}
    for pair,stage in zip(J,S0):
        c,V=check(stage)
        m0,P0=quotient(Q,47,[pair])
        assert m0==stage['map'] and c==P0[0]|P0[1] and all(q<=p for q,p in zip(V,P0)) and len(c)==235
    m,S=quotient(Q,47,J)
    assert m==w['map'] and not S[0]&S[1] and S[0]|S[1]==H
    flips=set(map(tuple,w['flips']))
    assert flips=={(23,25),(21,34),(11,29)} and [q^flips for q in S]==R
    assert not clique8(45,H) and {edge(m[u],m[v])for u,v in combinations(range(39,46),2)}<=H
    L,N=patches(A,J,w['outside'])
    assert L==[{0,1,5},{0,1,5},{0,4},{0,2,4}] and N==[24,4,2,0]
    print('Independent B reproduction: rank nine, pages 112+125, local counts 5/1/1/0.')
    print('Two more native folds: 45/232 [113+119], exact nine, local counts 24/4/2/0.')

if __name__=='__main__':
    main()
