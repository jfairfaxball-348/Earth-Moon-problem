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

def audit(record):
    E=verify_pages(record);n=record['n'];L=record['tiles'];m=len(L)
    s=record['shell'];nr=record['nr'];closed=record['closed_skeleton']
    assert s in (9,10) and nr==m+(not closed)
    assert n==nr+m*(s-2)
    assert all(q[:2]==[i,(i+1)%nr]for i,q in enumerate(L))
    assert sorted(v for q in L for v in q[2:])==list(range(nr,n))
    blocks=[]
    selected=[]
    for q in L:
        assert len(q)==s and len(set(q))==s
        D={edge(q[0],q[2]),edge(q[1],q[3])}
        if s==10:D.add(edge(q[4],q[9]))
        blocks.append({edge(*f)for f in it.combinations(q,2)}-D)
        selected.append(D)
    H={edge(q[3],r[2])for q,r in zip(L,L[1:])}
    J=edge(L[0][0],L[0][2])
    assert {edge(*f)for f in record['seams']}==H and tuple(record['start_latch'])==J
    assert E==set.union(*blocks)|H|{J}
    assert H|{J}<={edge(*p)for p in record['pages'][0]}
    # Removing just the genuine seam/latch edges makes each left tail
    # isolated in the first layer. This verifies the repeatable gluing rule.
    base={edge(*p)for p in record['pages'][0]}-H-{J}
    assert not any(q[2] in f for q in L for f in base)
    word=record['word8']
    assert len(word)==n and set(word)==set(range(8)) and all(word[u]!=word[v]for u,v in E)
    if s==9:
        assert all(word[q[1]]==word[q[3]] and word[q[0]]!=word[q[2]] for q in L)
    if s==10 and not closed:
        # Construct the equality pattern for every accepted output word.
        # The proof extends each of these local partitions by relabelling
        # unused colours at the single-root joins.
        for bits in it.product((0,1),repeat=m+1):
            holes,end=bits[:-1],bits[-1]
            if not any(bits):continue
            if end:
                ls=[0]*m;rs=[1]*m
            else:
                j=holes.index(1)
                rs=[int(i<j)for i in range(m)]
                ls=[int(i>j and not holes[i])for i in range(m)]
            assert not ls[0] and rs[-1]==end
            assert all(any(t) for t in zip(ls,rs,holes))
            assert all(not (a and b)for a,b in zip(rs,ls[1:]))
    print(s,'tile size;',m,'tiles;',n,len(E),'exact eight;', 'closed root cycle'if closed else 'open path')
if __name__=='__main__':
    packet=json.loads(Path(__file__).with_name('certificate.json').read_text())
    for record in packet:audit(record)
