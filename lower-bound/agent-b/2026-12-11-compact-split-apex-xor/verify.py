#!/usr/bin/env python3
"""Replay the rank-nine donor, free two-match NAND and 21-vertex reciprocal overlap."""
from itertools import combinations
from pathlib import Path
import json
from rotation_replay import edge,verify_pages

def all_pairs(V):return set(combinations(sorted(V),2))
def pages(d):return [set(map(tuple,p))for p in d['pages']]

def witnesses(d,E,expected):
    A=set()
    for j,w in d['witnesses'].items():
        if w is None:continue
        assert len(w)==d['n'] and all(type(c)is int and 0<=c<9 for c in w)
        assert all(w[u]!=w[v]for u,v in E)
        m=sum((1<<i)for i,(u,v) in enumerate(d['ports'])if w[u]==w[v])
        assert m==int(j);A.add(m)
    assert A==expected

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    o=d['source_or'];O=verify_pages(o)
    assert o['n']==10 and O==all_pairs(range(10))-{(0,5),(1,6),(2,7)}
    assert all(2 not in t for t in o['pages'][0]) and all(7 not in t for t in o['pages'][1])
    a=d['source_nand'];N=verify_pages(a)
    q=a['original'];E=verify_pages(q)
    assert verify_pages(a['unsplit'])==E and a['unsplit']['pages']==q['pages']
    assert q['n']==14 and q['base']==12 and q['terminals']==[12,13]
    H=set(range(12));F={e for e in E if set(e)<=H}
    C=all_pairs(H)-F;S={u for e in C for u in e}
    assert 0 not in S and len(F)==56 and len(S)==7 and not any(all_pairs(T)<=C for T in combinations(S,3))
    w=q['word9']
    assert len(w)==14 and len(set(w[:12]))==9 and all(0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in E)
    assert (12,13)not in E and all((i,12)in E or (i,13)in E for i in H)
    # Independent classes in F have size at most two; seven possible
    # pair endpoints save at most three colours. Thus F requires nine.
    # Equal covering terminals would forbid their colour on all of F.
    assert a['n']==15 and a['ports']==[[12,13],[0,14]]
    Q=pages(a);P=pages(q)
    assert Q==[P[0],{edge(*(14 if u==0 else u for u in e))for e in P[1]}]
    assert all(14 not in e for e in Q[0]) and all(0 not in e for e in Q[1])
    witnesses(a,N,{0,1,2})
    # If the split pair matches, reidentification restores the two
    # different covering terminals, so the reference match must fail.
    M={int(k):v for k,v in d['map'].items()}
    assert sorted(M)==list(range(15)) and len(set(M.values()))==15
    assert set(M.values())&set(range(10))=={0,2,5,7} and set(M.values())|set(range(10))==set(range(21))
    E=verify_pages(d)
    assert len(E)==109 and d['n']==21 and E==O|{edge(M[u],M[v])for u,v in N}
    assert d['ports']==[[2,7],[0,5],[1,6]]
    assert [edge(M[u],M[v])for u,v in a['ports']]==[(2,7),(0,5)]
    witnesses(d,E,{1,2,4,5,6})
    # The 11-site body after deleting 0 still saves at most three
    # colours, so it needs eight. Thus in an eight-colouring covering
    # terminals cannot match (x false), even after splitting 0. If the
    # split copies match (y true) the full 12-site rank-nine body returns.
    # So x and y are both false; a 10-site matching body needs at least
    # two hits in eight colours. The single remaining z cannot suffice.
    print('21/109 exactly nine: exact (x or y or z) and not both x and y')
    print('15/68 sparse opposite-isolate NAND2; all labelled pages and witnesses pass')
if __name__=='__main__':main()
