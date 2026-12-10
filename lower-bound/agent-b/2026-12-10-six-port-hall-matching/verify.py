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

def match(k, excluded):
    use={}
    def augment(reader,seen):
        for colour in range(k):
            if colour in excluded[reader] or colour in seen:continue
            seen.add(colour)
            if colour not in use or augment(use[colour],seen):
                use[colour]=reader
                return True
        return False
    return all(augment(r,set()) for r in range(len(excluded)))

def modes(E,P,A,k):
    L=[set(v for v in P if (v,a) in E or (a,v) in E) for a in A]
    c={}
    def rec(i):
        if i==len(P):
            yield dict(c), match(k,[{c[v] for v in T} for T in L])
            return
        x=P[i]
        for colour in range(min(k-1,1+max(c.values(),default=-1))+1):
            if any(colour==c[u] and edge(x,u) in E for u in c):continue
            c[x]=colour
            yield from rec(i+1)
            del c[x]
    yield from rec(0)

def verify_gate(record,kind):
    E=verify_pages(record)
    n=record['n'];A=record['authority']
    P=sorted(set(range(n))-set(A));pairs=record.get('classes',record.get('pairs'))
    assert set(P)=={v for q in pairs for v in q} and len(P)==2*len(pairs)
    assert all(edge(*f) in E for f in it.combinations(A,2))
    assert all(edge(*q) not in E for q in pairs)
    assert all(any(edge(u,v) in E for u,v in it.product(a,b)) for a,b in it.combinations(pairs,2))
    if kind=='complete':
        assert len(E)==54 and len(A)==7
        assert all(edge(u,v) in E for a,b in it.combinations(pairs,2) for u,v in it.product(a,b))
    if kind=='matching':
        assert len(E)==45 and len(A)==7
        rails=record['native_rails']
        assert len(rails)==3 and set(P)=={v for f in rails for v in f}
        assert {edge(*f) for f in rails}=={e for e in E if set(e)<=set(P)}
    if kind!='fold':
        points=[tuple(int(edge(a,q[1]) in E)for q in pairs)for a in A]
        X=[tuple(x-y for x,y in zip(p,points[0]))for p in points[1:]]
        assert any(sum(u[j]*(v[(j+1)%3]*w[(j+2)%3]-v[(j+2)%3]*w[(j+1)%3])
                       for j in range(3))!=0 for u,v,w in it.combinations(X,3))
        assert all(len([v for v in q if edge(a,v) in E])==1 for a in A for q in pairs)
    else:
        assert len(A)==8 and record['actual_pivot'] in A
    word=record.get('word')
    if isinstance(word,dict):word=[word[str(v)] for v in range(n)]
    if word is not None:
        assert len(word)==n and len(set(word))<=9 and all(word[a]!=word[b] for a,b in E)
    modes9=list(modes(E,P,A,9))
    assert any(ok for w,ok in modes9)
    assert any(all(w[u]==w[v] for u,v in pairs) for w,ok in modes9)
    for w,ok in modes9:
        eq=all(w[u]==w[v] for u,v in pairs)
        assert not (eq and ok)
        assert ok == (not eq)
    if kind=='complete':assert len(modes9)==8
    if kind=='matching':assert len(modes9)==87
    if kind=='fold':assert sum(not ok for w,ok in modes9)==1
    if 'ghost_rot' in record:
        for raw,R in zip(record['pages'],record['ghost_rot'],strict=True):
            if R is None:continue
            F={edge(*f)for f in raw+record['native_rails']}
            verify_pages(dict(n=n,pages=[sorted(F),[]],rot=[R,[[]for _ in range(n)]]))
    if 'exact_profile' in record:
        m7=list(modes(E,P,A,7))
        assert list(record['exact_profile'])==[len(modes9),sum(ok for w,ok in modes9),
                                             len(m7),sum(ok for w,ok in m7)]
    rank=next(k for k in range(len(A),10) if any(ok for w,ok in modes(E,P,A,k)))
    return (n,len(E),rank,len(modes9),sum(ok for w,ok in modes9))

def verify_board(B):
    E=verify_pages(B)
    n=B['n'];Q={edge(*f) for f in B['missing']}
    assert n==12 and len(E)==60 and len(Q)==6 and {v for f in Q for v in f}==set(range(n))
    assert E|Q==set(it.combinations(range(n),2)) and not E&Q
    return [len(p) for p in B['pages']]

if __name__=='__main__':
    obj=json.loads(Path(__file__).with_name('certificate.json').read_text())
    from collections import Counter
    for kind in ['complete','matching','fold']:
        print(kind, dict(Counter(verify_gate(x,kind) for x in obj[kind])))
    print('six antipodal pairs, page sizes',verify_board(obj['board']))
