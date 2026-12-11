#!/usr/bin/env python3
"""Replay the rank-nine base and three physically covered colour outputs."""
from pathlib import Path
import itertools as I,json
from rotation_replay import verify_pages,edge
from exhaustive_eight import try8

def isword(w,n,E):
    assert len(w)==n and all(type(c)is int and 0<=c<9 for c in w)
    assert all(w[u]!=w[v]for u,v in E)

def main():
    d=json.loads(Path(__file__).with_name('certificate.json').read_text())
    E=verify_pages(d);F=verify_pages(d['body'])
    A=set(range(20));assert d['n']==23 and len(E)==117 and len(F)==97
    assert F=={e for e in E if set(e)<=A}
    ok,_=try8(20,F,d['body']['clique']);assert not ok
    a,b,c=d['terminal'];assert (a,b,c)==(20,21,22)
    P=[set(map(tuple,p))for p in d['pages']];parts=[[set(q)for q in v]for v in d['parts']]
    assert E==F|{(u,v)for v,p0 in zip((a,b,c),parts)for q in p0 for u in q}
    for v,p0 in zip((a,b,c),parts):
        for j,r in enumerate(p0):
            assert r<=A and {(u,v)for u in r}<=P[j]
    S,T,U=[set.union(*q)for q in parts]
    assert S|T|U==A and len(S)+len(T)+len(U)==len(A)
    assert sorted(S)==d['outlets'] and len(S)==3 and all(edge(u,v)in F for u,v in I.combinations(S,2))
    assert not parts[0][1] and all(a not in e for e in P[1])
    for m,w in d['modes'].items():
        if w is None:continue
        isword(w,23,E)
        assert int(m)==sum((1<<j)for j,(u,v)in enumerate(((a,b),(a,c),(b,c)))if w[u]==w[v])
    assert {int(m)for m,w in d['modes'].items()if w is not None}=={0,1,2,4}
    # If b=c, all other old sites are barred from that one hue.
    # The rank-nine body must use it, so it occurs on exactly one of S.
    for v,w in d['choices'].items():
        isword(w,23,E)
        assert w[b]==w[c]==w[int(v)] and w[a]!=w[b]
    assert {int(v)for v in d['choices']}==S
    print('23/117 exactly nine: if the two covers match, their hue occurs on one triangle outlet, with all three possible')
if __name__=='__main__':main()
