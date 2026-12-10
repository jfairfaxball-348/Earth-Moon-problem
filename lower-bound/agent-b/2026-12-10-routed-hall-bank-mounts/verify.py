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

def same(a,b):
    return edge(a,b)

def cliq(E,C):
    return all(edge(u,v) in E for u,v in it.combinations(C,2))

def audit_word(E,n,W,k):
    assert len(W)==n and set(W)<=set(range(k))
    assert all(W[u]!=W[v]for u,v in E)

def inspect_two(z):
    E=verify_pages(z);n=z['n']
    A,B=map(set,z['old_banks'])
    assert len(A)==len(B)==8 and A==set(range(8)) and B==set(range(8,16))
    assert cliq(E,A) and cliq(E,B)
    cross={edge(u,v)for u in A for v in B if edge(u,v) in E}
    assert cross=={edge(*f)for f in z.get('actual_cross',[])}
    private={}
    for g in z['gates']:
        H=set(g['authority']);P,Q=map(set,g['ports'])
        assert len(H)==7 and P<=A and Q<=B and len(P)==len(Q)==3
        assert cliq(E,H) and not H&private.keys()
        groups=[]
        for u in H:
            S={v for v in range(n)if v!=u and edge(u,v)in E}-H
            assert S==P or S==Q
            groups.append(S==P)
            private[u]=1
        assert 2<=sum(groups)<=5
    assert set(private)==set(range(16,n))
    audit_word(E,n,z['word9'],9)
    if z.get('word8') is not None:audit_word(E,n,z['word8'],8)
    def counts(k):
        # Fix the first clique to names 0..7; enumerate the second without symmetry assumptions.
        G=[(set(x['ports'][0]),[v-8 for v in x['ports'][1]])for x in z['gates']]
        X=[(u,v-8)for u,v in cross]
        cap=k-7
        return sum(1 for w in it.permutations(range(k),8)
                   if not any(w[v]==u for u,v in X)
                   and all(len(P&{w[j]for j in Q})<=cap for P,Q in G))
    if 'proper9_port_matchings'in z:
        q=counts(9);assert q==z['proper9_port_matchings']
        c8=counts(8)
        print('two actual K8 shores:',n,len(E),'nine-colour compatible normalized matchings',q,'eight-colour compatible',c8)
    else:
        print('two actual K8 shores:',n,len(E),'exact rank eight',z.get('word8') is not None)

def inspect_three(z):
    E=verify_pages(z);n=z['n']
    banks=list(map(set,z['banks']));assert all(len(x)==8 and cliq(E,x)for x in banks)
    B=set.union(*banks);assert len(B)==24
    slots={v:j for j,R in enumerate(z['bank_rails'])for v in R}
    assert len(slots)==6 and all(set(R)<=b and edge(*R)in E for R,b in zip(z['bank_rails'],banks,strict=True))
    Hset=set()
    for g in z['gates']:
        H=set(g['authority']);pairs=g['pairs']
        assert len(H)==7 and not H&Hset and cliq(E,H)
        Hset|=H
        assert {v for f in pairs for v in f}==set(slots)
        assert {tuple(sorted(slots[v]for v in f))for f in pairs}=={(0,1),(0,2),(1,2)}
        for u in H:
            Q={v for v in range(n)if v!=u and edge(u,v)in E}-H
            assert len(Q)==3 and all(len(Q&set(f))==1 for f in pairs)
        bit=[[int(edge(q,w)in E)for p,q in pairs]for w in sorted(H)]
        dif=[tuple(x-y for x,y in zip(p,bit[0]))for p in bit[1:]]
        assert any(sum(a[k]*(b[(k+1)%3]*c[(k+2)%3]-b[(k+2)%3]*c[(k+1)%3])for k in range(3))
                   for a,b,c in it.combinations(dif,3))
        for P in z['pages']:
            P={edge(*f)for f in P}
            todo=set(H)
            while todo:
                stack=[min(todo)];seen=set(stack);ports=set()
                for u in stack:
                    ports.update(slots[v]for v in slots if edge(u,v)in P)
                    for v in H-seen:
                        if edge(u,v)in P:
                            stack.append(v);seen.add(v)
                todo-=seen
                assert len(ports)<=2
    assert B|Hset==set(range(n))
    audit_word(E,n,z['word9'],9)
    if z.get('word8')is not None:audit_word(E,n,z['word8'],8)
    print('three actual K8 shores:',n,len(E),'gates',len(z['gates']),'exact rank eight',z.get('word8') is not None)

if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for z in data['two']:inspect_two(z)
    for z in data['three']:inspect_three(z)
