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
    D=json.loads(Path(__file__).with_name('orthogonal.json').read_text())
    d,b,g=[D[k]for k in ('base','B','next')]
    A,P=check(d);B,Q=check(b);G,R=check(g)
    p=(11,41);q=(11,42)
    assert A==B and P==Q and len(A)==274
    assert G==A|{p,q} and len(G)==276 and list(map(len,R))==[137,139]
    assert R==[P[0]|{q},P[1]|{p}] and not clique8(51,G)
    H={e for e in A if e[1]<41};verify_donor(D,H)
    def valid(w):
        assert len(w)==41 and set(w)==set(range(9)) and all(w[u]!=w[v]for u,v in H)
    x,=b['both_required'];w=x['word'];valid(w)
    J=[(8,45),(3,49),(43,46)]
    assert [count(A-{e for e,bit in zip(J,k)if not bit},w)for k in product((0,1),repeat=3)]==[2896,1348,1128,432,1960,412,696,0]
    assert all(len(x[k])==51 and x[k][:41]==w and all(x[k][u]!=x[k][v]for u,v in A-{e})for k,e in [('A_only',J[1]),('B_only',J[0])])
    w=g['blocked'];valid(w)
    L=[set(range(9))-{w[u]for u in range(41)if (u,v)in E}for E in (A,G)for v in (41,42,43)]
    assert L==[{6,7,8},{6,7,8},{6,7},{6,7},{6,7},{6,7}]
    nums=[count(E,w)for E in (A,G-{p},G-{q},G)]
    assert nums[-1]==0 and min(nums[:3])>0
    S={v:{u for u in range(44)if(u,v)in G}for v in range(44,51)}
    assert S[44]=={2,3,11,28} and S[47]=={2,3,16,28} and S[48]=={16,21,28} and (11,16)in H
    assert sorted(map(len,S.values()),reverse=True)==[6,4,4,4,4,4,3]
    for k,ww in D['modes'].items():
        valid(ww)
        LL=[set(range(9))-{ww[u]for u in range(41)if (u,v)in G}for v in (41,42,43)]
        U={z[-1]for z in product(*LL)if len(set(z))==3}
        assert U=={'200':{0,6},'201':{2},'300':{0,6},'310':{0,5,6,8},'311':{2}}[k] and count(G,ww)==0
    print('B #1402 independent witness replayed: 2896/1348/1128/432/1960/412/696/0')
    print('51/276 [137+139], exact nine; new triangle tap grid (neither/second only/first only/both):',nums)

if __name__=='__main__':
    main()
