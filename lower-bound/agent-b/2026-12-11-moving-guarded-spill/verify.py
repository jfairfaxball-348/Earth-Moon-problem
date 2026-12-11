#!/usr/bin/env python3
"""Check literal planar layers, an old seven-frame, and its exact spill projection."""
from itertools import combinations, product
import json
from pathlib import Path
from rotation_replay import edge, verify_pages

def clique(V):
    return set(combinations(sorted(V),2))

def infer(d,E):
    old=set(range(9))
    K={0,1,2,3,11,12}
    C=(4,6,8,5,7)
    H=clique(K)|{edge(u,v) for u,v in product(K,C)}|{edge(u,v) for u,v in zip(C,C[1:]+C[:1])}
    assert H<=E  # literal K6 join C5, hence rank at least nine
    F=list(d['initial_frame'])
    assert len(F)==len(set(F))==7 and {11,12}<=set(F)
    assert clique(F)-E=={(9,10)}
    assert all(edge(u,9) in E or edge(u,10) in E for u in old)
    # The old nine body sites use all seven hues outside the two pins.
    # Tips 9 and 10 see the pins and jointly see the old body, so they
    # cannot agree. All seven initial roles therefore have distinct hues.
    i,r,v=d['first']
    assert (i,r,v)==(4,13,16) and F[i]==r
    assert {edge(u,v) for u in F}<=E
    F[i]=v  # 13 now names one of the two spare hues.
    tails=[]
    for slot,u,v,must in d['steps']:
        assert F[slot]==u and u!=r and not must and v not in F
        assert {edge(q,v) for q in (set(F)-{u})|{r}}<=E
        tails.append((u,v));F[slot]=v
    assert F==d['frame'] and len(tails)==3
    assert len({u for u,v in tails})==3 and not {u for u,v in tails}&{v for u,v in tails}
    # Abstract names, not a graph quotient: v copies old u or takes the
    # sole spare other than r. Only a noncopy replaces the spare by u.
    port=[edge(u,b) for (u,a),(v,b) in combinations(tails,2)]
    laws={}
    for bits in product(range(2),repeat=3):
        spare=-1
        labels={}
        for i,(u,v) in enumerate(tails):
            if bits[i]:
                labels[v]=u
            else:
                labels[v]=spare
                spare=u
        mode=sum(a<<i for i,a in enumerate(bits))
        laws[mode]=[int(labels[b]==u) for u,b in port]
    return tails,port,laws

def verify(d):
    E=verify_pages(d)
    assert d['n']==20
    pairs,spill,laws=infer(d,E)
    extra={tuple(e) for e in d['extra']}
    assert extra<=set(spill)&E
    assert E&set(spill)==extra
    allowed={i for i,value in laws.items() if all(not value[spill.index(e)] for e in extra)}
    assert set(map(int,d['words']))==allowed
    for i,w in d['words'].items():
        assert len(w)==20 and len(set(w))==9 and all(w[u]!=w[v] for u,v in E)
        assert sum(int(w[u]==w[v])<<j for j,(u,v) in enumerate(pairs))==int(i)
        assert laws[int(i)]==[int(w[u]==w[v]) for u,v in spill]
    print('verified:',d['n'],list(map(len,d['pages'])), 'ordinary nine-colour modes',sorted(allowed), 'spill comparisons',spill)

if __name__=='__main__':
    for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):
        verify(d)
