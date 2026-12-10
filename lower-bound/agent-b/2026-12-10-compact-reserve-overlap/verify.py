"""Sphere rotations, exact nine-colour marker projections and real protected edges."""
from pathlib import Path
from itertools import combinations
import json
from rotation_replay import verify_pages,edge
from replay_compact_independent import compact,receiver,accepts

def masks(E,m,R):
    return [[v for v in range(m) if edge(v,u) in E] for u in R]

def exact_projection(S,d,E):
    _,F,_,W,V=compact(S)
    m=len(S['marks'])
    old={e for e in E if max(e)<m}
    assert F<=old
    P=[w for w in V if all(w[u]!=w[v]for u,v in old)]
    n=d['n']
    if 'core' not in d:
        R=list(range(m,n))
        assert set(combinations(R,2))<=E
        return len([w for w in P if accepts(masks(E,m,R),w)]),None
    R=d['core'];T=[d['prior_tip'],n-1]
    assert sorted(set(R)|set(T))==list(range(m,n)) and len(R)==7 and len(T)==2
    assert set(combinations(sorted(R),2))<=E
    assert all(edge(a,b) in E for a in R for b in T) and edge(*T) not in E
    C=masks(E,m,R);A=masks(E,m,T)
    def pots(w):
        gap=lambda U:{w[u]for u in U}
        L=[gap(U) for U in C]
        M=[gap(U) for U in A]
        K=range(9)
        hits=0
        for c,h in combinations(K,2):
            if any({c,h}<=q for q in M):
                continue
            Z=set(K)-{c,h}
            hits+=receiver([Z-U for U in L])
        return hits
    V=[pots(w) for w in P]
    return sum(v>0 for v in V),sum(V)

def main():
    D=json.loads(Path(__file__).with_name('certificate.json').read_text())
    A=D['sources']
    for S in A:
        compact(S)
    for d in D['controls']:
        S=A[d['source']];F=verify_pages(S);E=verify_pages(d)
        assert F<=E
        r=tuple(d['reserve']);w=d['rank9_before'];x=d['word9'];n=d['n']
        assert r in E and len(w)==len(x)==n and set(w)==set(x)==set(range(9))
        assert w[r[0]]==w[r[1]] and all(w[u]!=w[v]for u,v in E-{r})
        assert all(x[u]!=x[v]for u,v in E)
        a,b=exact_projection(S,d,E)
        assert a==d['actual_marker_modes']
        if b is not None:
            assert b==d['new_pair_potential']
        print(d['source'],d['kind'],n,len(E),'reserve',r,'marker modes',a,'omitted pairs',b)

if __name__=='__main__':
    main()
