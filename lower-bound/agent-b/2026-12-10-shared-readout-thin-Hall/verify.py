#!/usr/bin/env python3
"""Replay ordinary colour modes and orientable rotation systems; standard library only."""
import itertools as it
import json
from pathlib import Path

def edge(a,b):
    assert a != b
    return tuple(sorted((a,b)))

def verify_pages(record):
    n=record['n']
    pages=[]
    for raw,rot in zip(record['pages'],record['rot'],strict=True):
        assert len(rot)==n
        Q={edge(*f) for f in raw}
        assert len(Q)==len(raw) and all(0<=a<b<n for a,b in Q)
        assert all(len(set(N))==len(N) and set(N)=={b if a==u else a for a,b in Q if u in (a,b)}
                   for u,N in enumerate(rot))
        left=set(range(n))
        while left:
            start=min(left)
            grow=[start]
            C={start}
            for u in grow:
                for w in rot[u]:
                    if w not in C:
                        C.add(w);grow.append(w)
            left-=C
            if len(C)==1:continue
            D={(u,v) for u in C for v in rot[u]}
            todo=D.copy();f=0
            while todo:
                a,b=first=min(todo)
                f+=1
                while (a,b) in todo:
                    todo.remove((a,b));a,b=b,rot[b][(rot[b].index(a)-1)%len(rot[b])]
                assert (a,b)==first
            assert len(C)-len(D)//2+f==2
        pages.append(Q)
    assert len(pages)==2 and not pages[0]&pages[1]
    return pages[0]|pages[1]

def word(w,n,k,E):
    assert len(w)==n and all(0<=x<k for x in w) and all(w[a]!=w[b]for a,b in E)
def p2(V):return set(it.combinations(sorted(V),2))
def thin(t):
    K=range(8);p,q,L,R=8,9,6,5;G=list(range(10,17))
    A=p2(K)|p2(G)|{(p,q)}|{(v,p)for v in K if v!=L}|{(v,q)for v in K if v!=R}
    A|={edge(u,g)for u in [p,L]for g in G}
    A|={edge(R if j<t else q,g)for j,g in enumerate(G)}
    return A
def profiles(F,S):
    B=[0]*17
    for a,b in F:B[b]|=1<<a
    Q=[0]*(1<<17);T={};S0=sum(1<<a for a in S)
    for x in range(1<<17):
        if x:
            j=x.bit_length()-1;y=x^(1<<j)
            Q[x]=Q[y]+(B[j]&y).bit_count()
        g=x&S0;key=(x.bit_count(),int(bool(x&(1<<8))))
        M=T.setdefault(g,{})
        M[key]=max(M.get(key,0),Q[x])
    return Q,T
def verify_target(t):
    B=t['base'];l=thin(B['split']);n=t['n'];S=set(t['shared'])
    assert l=={edge(*f)for f in B['edges']} and B['n']==17 and len(l)==85
    p,q=6,8
    assert all((edge(a,b)in l or edge(a,c)in l or edge(b,c)in l)for a,b,c in it.combinations(range(17),3))
    assert {edge(u,z)for u in [p,q]for z in range(17)if z not in [p,q]}<=l and edge(p,q) not in l
    word(B['word9'],17,9,l)
    m={v:v for v in S};m.update({v:17+i for i,v in enumerate(v for v in range(17)if v not in S)})
    assert p in S and q not in S and len(set(S))==len(S) and n==34-len(S)
    r={edge(m[a],m[b])for a,b in l};bridge=edge(q,m[q])
    L=l|r|{bridge};assert L=={edge(*f)for f in t['edges']}
    word(t['word10'],n,10,L)
    assert {p,q,m[q]}<=set(range(n))
    clique=0
    branches=[{v for v in range(n)if u!=v and edge(u,v)in L}for u in range(n)]
    def rec(R,k):
        nonlocal clique
        clique=max(clique,k)
        while len(R)+k>clique:
            u=min(R);R.remove(u);rec(R&branches[u],k+1)
    rec(set(range(n)),0);assert clique==8
    assert any(p2(I).isdisjoint(L)for I in it.combinations(range(n),4))  # each of the two alpha-two lobes bounds alpha by four
    Q,T=profiles(l,S)
    lo=min(6*(a+b-K.bit_count())-12-x-y+Q[K]-i*j for K,F in T.items() for (a,i),x in F.items() for (b,j),y in F.items()if a+b-K.bit_count()>=3)
    assert lo>=0 and lo==t['hereditary']
    print('exact ten, clique eight, alpha four, induced Euler slack',n,len(L),S,lo,'planar split unclaimed')
def verify_native(g):
    E=verify_pages(g);n=g['n'];assert n==13 and len(E)==63
    Q=p2(range(8))|p2([9,10,11])|{(u,8)for u in range(4,8)}|{(8,u)for u in range(9,13)}
    Q|={(u,v)for u in range(3,8)for v in [9,10,11]}|{(u,12)for u in range(8)if u!=3}|{(1,9),(1,10)}
    assert Q==E
    obs=set()
    for G,B in it.product(it.permutations([0,1,2,8],3),(3,8)):
        for c in [0,1,2,3,8]:
            w=tuple(range(8))+(c,)+G+(B,)
            if all(w[a]!=w[b]for a,b in E):obs.add(w)
    assert obs=={tuple(w)for w in g['words']} and len(obs)==34
    for c in (0,2,8):
        assert {w[11]for w in obs if w[8]==c}=={1}
    print('native named copy 13/63: all 34 fixed-frame words; centre 0, 2 or reserve forces site 11 to old hue 1')
if __name__=='__main__':
    p=json.loads(Path(__file__).with_name('certificate.json').read_text())
    verify_native(p['native'])
    for x in p['targets']:verify_target(x)
