#!/usr/bin/env python3
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import edge, verify_pages

def clique(A):
    return {edge(u,v) for u,v in combinations(A,2)}

def edges(d):
    raw=d['edges']
    E={edge(*a) for a in raw}
    assert len(raw)==len(E)
    return E

def proper(w,E,n):
    assert len(w)==n and set(w)==set(range(9))
    assert all(w[x]!=w[y] for x,y in E)

def full(d):
    n=d['n']
    B=clique(range(2,9))
    for i,(x,y,z,s) in enumerate(d['splices']):
        assert x<z and y<z and z==9+6*i
        L=list(range(z,z+6))
        B.remove(edge(x,y))
        if s==0:
            B|=clique([x,*L])-{edge(x,z)}
            B.add(edge(y,z))
        else:
            assert 1<=s<=5
            B|=clique(L)|{edge(x,u) for u in L[:s]}|{edge(y,u) for u in L[s:]}
    t=d['sew']
    assert n==6*t+3 and len(d['splices'])==t-1
    E=clique([0,1])|B|{(u,v)for u in (0,1)for v in range(2,n)}
    assert E==edges(d) and len(E)==32*t+4
    P=verify_pages(d)
    assert P[0]|P[1]==E
    proper(d['word9'],E,n)
    anchors=[a for a in range(n)if all(a==b or edge(a,b) in E for b in range(n))]
    assert anchors==d['anchors']==[0,1]
    assert not any(clique(Q)<=E for Q in combinations(range(n),9))
    print(f'{n}/{len(E)} rank nine, exactly two universal vertices, two spherical pages {tuple(map(len,P))}')
    return E

def key(E):
    return frozenset(E)

if __name__=='__main__':
    d=json.loads(Path(__file__).with_name('graphs.json').read_text())
    bases={key(full(p)):p for p in d['donors']}
    for a in d.get('readers',[]):
        H=edges(a['source'])
        assert key(H) in bases
        E=edges(a)
        n=a['n'];r=a['old']
        assert n==r+1
        P=verify_pages(a)
        U={u for u in range(r)if (u,r) in E}
        assert P[0]|P[1]==E and E==H|{(u,r)for u in U}
        assert len(U)==9 and {0,1}<=U
        hold=tuple(a['held'])
        w=a['word9_blank']
        proper(w,E-{hold},n)
        assert hold in E and hold[1]==r and w[hold[0]]==w[r]
        assert {w[u]for u in U}==set(range(9))
        proper(a['word9'],E,n)
        print(f'{n}/{len(E)} intact old donor and a drawn reserved reader contact, still nine')

    stack=d['stack']
    E=edges(stack)
    P=verify_pages(stack)
    assert stack['n']==25 and len(E)==136 and P[0]|P[1]==E and tuple(map(len,P))==(68,68)
    assert stack["root"]==21
    H={f for f in E if max(f)<21}
    assert key(H) in bases
    chain=stack['old_chain']+[stack]
    assert [s['n'] for s in chain]==[22,23,24,25]
    for step in chain:
        sn=step['n']
        v=sn-1
        A=edges(step)
        assert {q for q in A if max(q)<v}==H
        U={u for u in range(21) if (u,v) in A}
        assert len(U)==9 and {0,1}<=U and A-H=={(u,v)for u in U}
        hold=tuple(step['held'])
        assert hold in A-H and A<=(P[0]|P[1])
        w=step['word9_blank']
        proper(w,A-{hold},sn)
        assert w[hold[0]]==w[hold[1]] and {w[u]for u in U}==set(range(9))
        H=A
    assert H==E
    proper(stack['word9'],E,25)
    print('25/136: 68+68 spherical, intact 21/100 Ore core, four real held additions with successive blank words, still nine')
