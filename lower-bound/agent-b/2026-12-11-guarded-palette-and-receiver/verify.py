#!/usr/bin/env python3
"""Replay a native palette mismatch and a receiver with one possible paired hue."""
from pathlib import Path
from functools import lru_cache
from itertools import combinations
import json
from rotation_replay import verify_pages
from exit_projection import projection

def word(n,E,w):
    assert len(w)==n and set(w)==set(range(9)) and all(w[a]!=w[b]for a,b in E)

def receiver(d):
    E=verify_pages(d);assert d['n']==17 and len(E)==87
    w=d['word9'];word(17,E,w)
    R=d['receiver'];B=set(range(17))-{R}
    assert len(B)==16 and all(any(e in E for e in combinations(t,2)) for t in combinations(sorted(B),3))
    # All nine colours are already used on the joined rank-nine old 11.
    K=set(d['original_clique']);C=set(d['original_rim'])
    assert len(K)==6 and len(C)==5 and not K&C
    assert all(e in E for e in combinations(sorted(K),2))
    assert all(tuple(sorted((a,b)))in E for a in K for b in C)
    assert all(sum(tuple(sorted((a,b)))in E for b in C-{a})==2 for a in C)
    @lru_cache(None)
    def maxpairs(S):
        if not S:return 0
        a,*T=S
        return max([maxpairs(tuple(T))]+[1+maxpairs(tuple(c for c in T if c!=b))for b in T if (a,b)not in E])
    allowed={v for v in B if tuple(sorted((R,v)))not in E}
    singleton=[(u,)for u in sorted(allowed)if maxpairs(tuple(sorted(B-{u})))>=7]
    paired=[(u,v)for u,v in combinations(sorted(allowed),2)
            if (u,v)not in E and maxpairs(tuple(sorted(B-{u,v})))>=6]
    assert paired==[(5,11)]
    assert singleton==list(map(tuple,d['singleton_class_candidates']))
    print('17/87 exact receiver classes',singleton,paired)

def mismatch(d):
    E=verify_pages(d);assert d['n']==20 and len(E)==104
    root,c1,c2,e1,e2=d['marked']
    assert {(root,u) for u in (c1,c2,e1,e2)}<E
    assert (c1,c2)in E and (e1,e2)in E
    M=projection(20,E,d['marked'])
    A={tuple(map(int,k.split(','))):w for k,w in d['full_projection'].items()}
    assert set(A)==set(M)=={(0,1,2,1,3),(0,1,2,2,3),(0,1,2,3,2),(0,1,2,3,4)}
    for p,w in A.items():
        word(20,E,w)
        a=[w[i]for i in d['marked']]
        table={c:i for i,c in enumerate(dict.fromkeys(a))}
        assert tuple(table[q] for q in a)==p
    assert all({p[1],p[2]}!={p[3],p[4]} for p in M)
    print('20/104: all four exact guarded palette modes, none equal')

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    receiver(d['B_receiver']);mismatch(d['B_mismatch'])
if __name__=='__main__':main()
