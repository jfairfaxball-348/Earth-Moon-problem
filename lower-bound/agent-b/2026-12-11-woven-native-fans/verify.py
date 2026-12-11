#!/usr/bin/env python3
"""Check the literal woven palette, its true old reserve and the moving reader."""
from itertools import combinations
import json
from pathlib import Path
from rotation_replay import edge,verify_pages

def complete(V):
    return set(combinations(sorted(V),2))

def word(F,w,n):
    assert len(w)==n and len(set(w))==9 and all(w[u]!=w[v]for u,v in F)

def check(d):
    F=verify_pages(d);T={0,1,2,3};S=set(d['frame'])-T
    word(F,d['word9'],d['n'])
    assert T<=set(d['frame']) and S and d['anchor'] in S
    required={(0,1),(1,2),(2,3),(0,3)}
    assert complete(T)&F==complete(T)-required
    assert {edge(u,v) for u,v,_,_ in d['wires']}==required
    occupied=set()
    for u,v,U,_ in d['wires']:
        B=set(U)
        assert len(U)==len(B)==11 and not B&(T|occupied)
        occupied|=B
        H=complete(B)&F
        K={x for x in B if all(edge(x,y) in H for y in B-{x})}
        assert len(K)==6
        R=B-K
        assert len(R)==5 and all(sum(edge(x,y)in H for y in R-{x})==2 for x in R)
        for x in B:
            assert edge(u,x) in F or edge(v,x) in F
        # The old six-clique and five-cycle use all nine hues; if the
        # two tips agree, their common hue is forbidden on this whole body.
    assert occupied&S=={d['anchor']}
    assert complete(S)<F and all(edge(u,v) in F for u in T for v in S)
    print('verified',d['n'],list(map(len,d['pages'])),'with',len(S)+4,'distinct marked hues and actual old anchor',d['anchor'])
    return F

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    a,r=D['eight'],D['seven_reader']
    assert len(a['frame'])==8 and len(r['frame'])==7
    check(a);E=check(r)
    x=r['reader'];a=r['omitted'];S=set(r['frame'])
    assert x not in S and a in S
    assert {u for u in S if edge(x,u) in E}==S-{a}
    for mode,w in [('copy',r['copy_word']),('spare',r['spare_word'])]:
        word(E,w,r['n'])
        assert (w[x]==w[a])==(mode=='copy')
        assert (w[x] not in {w[u]for u in S})==(mode=='spare')
    print('verified actual reader copy and outside-palette branches')

if __name__=='__main__':
    main()
