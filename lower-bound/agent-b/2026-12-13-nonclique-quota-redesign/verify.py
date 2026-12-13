#!/usr/bin/env python3
"""Ordinary palette transmission through a real nonclique bank."""
from pathlib import Path
from itertools import product,combinations
import json
from controls import geom,word
from rotation import edge,edges,sheet
import verify_double_tail
P=Path(__file__).resolve().parent

def K(U):return set(combinations(sorted(U),2))

def verify(d):
    n=d['n'];E=geom(d);word(d,E,8)
    A,B,U=d['A'],d['B'],d['bank']
    V=d.get('cycle',U[2:]); C=sorted(set(U)-set(V))
    assert n==len(A)+len(B)+7 and sorted(A+B+U)==list(range(n))
    assert len(V)==5 and len(C)==2 and len(B)==3 and len(A)==2
    bank=K(C)|{edge(j,k)for j,k in product(C,V)}|{edge(u,v)for u,v in zip(V,V[1:]+V[:1])}
    base=bank|K(A)|K(B)|{edge(u,v)for u,v in product(A+B,U)}
    assert base<=E and E-base<={edge(u,v)for u,v in product(A,B)}
    assert all(not K(T)<=E for T in combinations(range(n),8))
    # The private join K2 + C5 needs exactly five colours. The input
    # edge and output triangle together can use at most four in nine
    # colours. Their palettes must therefore overlap in at least one.
    # Conversely any compatible boundary assignment with <=4 hues
    # extends by using five remaining hues on the bank.
    if 'ghost' in d:
        G=edges(d['ghost'],n+1)
        assert G=={edge(u,n)for u in A}
        for q,r in zip(d['pages'],d['ghost_rot']):
            sheet(n+1,edges(q,n)|G,r)
    print('Native K8-free quota with a dual-page input port',n,len(E),[len(q)for q in d['pages']])

def tight(d):
    n=d['n'];E=geom(d);word(d,E,8)
    A=d['A'];B=d['B'];U=d['bank']; V=U[2:]; C=U[:2]
    assert n==12 and sorted(A+B+U)==list(range(n)) and len(E)==58
    bank=K(C)|{edge(j,k)for j,k in product(C,V)}|{edge(u,v)for u,v in zip(V,V[1:]+V[:1])}
    base=bank|K(A)|K(B)|{edge(u,v)for u,v in product(A+B,U)}
    comp=edges(d['comparisons'],n)
    cross={edge(u,v)for u,v in product(A,B)}
    assert E==base|comp and comp<=cross
    assert all(not K(T)<=E for T in combinations(range(n),8))
    flags=[tuple(e)for e in d['flags']]
    assert set(flags)==cross-comp
    expect=set()
    for k in (1,2):
        for S in combinations(range(len(flags)),k):
            if len({u for i in S for u in flags[i]})==2*k:
                expect.add(sum(1<<i for i in S))
    assert expect=={1,2,3,4,5}
    assert expect==set(map(int,d['mode_words']))
    for k,w in d['mode_words'].items():
        assert len(w)==n and all(0<=u<9 for u in w) and all(w[u]!=w[v]for u,v in E)
        assert int(k)==sum((1<<i)for i,(u,v)in enumerate(flags)if w[u]==w[v])
    for q,g,r in zip(d['pages'],d['ghost'],d['ghost_rot']):
        G=edges(g,n+1)
        assert G in ({edge(u,n)for u in A},{edge(u,n)for u in B})
        sheet(n+1,edges(q,n)|G,r)
    print('Native tightened quota with exact normalized flags',n,len(E),sorted(expect))

if __name__=='__main__':
    verify(json.loads((P/'nonclique-quota.json').read_text()))
    for q in json.loads((P/'tightened-quota.json').read_text()):tight(q)
    verify_double_tail.main()
