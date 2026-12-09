"""Replay the actual triangle and its exact union-palette projection."""
from pathlib import Path
import json
import itertools as I
import runpy
D=Path(__file__).resolve().parent
old=D.parent/'2026-12-09-couple-two-forks-on-the-same-nine-colour-donor'
base=runpy.run_path(str(old/'verify.py'))
# Parent assertions already ran in runpy.
v=base['v']
p=json.loads((old/'33-164.json').read_text())
q=json.loads((D/'33-165.json').read_text())
E=v['geometry'](q)
F=v['geometry'](p)
A,B=[list(map(tuple,p[k]))for k in ('first','second')]
S,T=map(set,q['sets'])
def connects(u,W):
    return {v['edge'](u,w)for w in W}
assert len(S)==len(T)==8 and S&T=={0,12}
assert S=={0,12,*range(19,25)} and T=={0,12,*range(26,32)}
assert set(I.combinations(sorted(S),2))-F == {e for i,e in enumerate(A) if not p["amask"]>>i&1}
assert set(I.combinations(sorted(T),2))-F == {e for i,e in enumerate(B) if not p["bmask"]>>i&1}
assert connects(13,S|T)|connects(25,S)|connects(32,T)<F
assert {(13,25),(13,32)}<=F and E==F|{(25,32)}
assert v['pages'](q)==[set(map(tuple,p['pages'][0])),set(map(tuple,p['pages'][1]))|{(25,32)}]
assert [len(r)for r in q['pages']]==[82,83]
def state(w):
    M=[sum((w[a]==w[b])<<k for k,(a,b)in enumerate(L))for L in (A,B)]
    return (*M,len({w[u]for u in S|T}))
def parse(s):
    return tuple(map(int,s.split(',')))
# The local verified states consist of one pair agreement (seven support
# hues) or two disjoint pair agreements (six). Receiver 13 sees the union.
old_expected=set()
new_expected=set()
for s in p['words']:
    a,b=parse(s)
    m=max(8-a.bit_count(),8-b.bit_count())
    for u in range(m,9):
        old_expected.add((a,b,u))
        if not (m==7 and a.bit_count()==b.bit_count()==1 and u==7):
            new_expected.add((a,b,u))
assert len(old_expected)==31 and len(new_expected)==23
assert set(map(parse,q['profile']))==new_expected
assert set(map(parse,q['ablation']))==old_expected-new_expected
for s,w in q['profile'].items():
    v['proper'](E,w,33,9)
    assert state(w)==parse(s)
for s,w in q['ablation'].items():
    v['proper'](F,w,33,9)
    assert state(w)==parse(s) and w[25]==w[32]
print('33/165, 82+83, exact nine; exact support profiles 23 vs 31 on edge deletion')
