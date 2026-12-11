#!/usr/bin/env python3
"""Replay the sparse conditional frame, its old rank obstruction, and both sheet drawings."""
import json
from itertools import combinations
from pathlib import Path
from rotation_replay import edge,verify_pages
D=Path(__file__).parent
data=json.loads((D/'drawings.json').read_text())
K=lambda U:set(combinations(sorted(U),2))
J=lambda A,B:{edge(u,v)for u in A for v in B}

F=set.union(*verify_pages(data['old_frame']));a,b=0,1
rails=[(8,9),(16,17),(24,25)]
rows=[set(range(z-6,z))for z,w in rails]
H=[J([min(U)],U-{min(U)})for U in rows];H[0].add((3,4))
expected={(0,1)}|K(u for u,v in rails)|K(v for u,v in rails)
for U,M,(u,v) in zip(rows,H,rails):
    expected|=(K(U)-M)|J(U,[a,b,u,v])|{edge(b,u),edge(u,v),edge(a,v)}
assert F==expected and len(F)==117
body=set(range(26))-{10,18}
# Each rail pair sees two distinct anchor colours, and its ends are distinct.
# In eight colours, a five-clique on the row leaves needs one of its two
# permitted anchor hues used by a rail, or all four anchor/rail colours
# would leave only four on the five leaves.  The two rail triangles allow
# each such anchor hue only once.  If 3!=4, all three rows have five distinct
# leaf colours, which is impossible even after deleting centres 10 and 18.

def proper(w,n,E,k):
    assert len(w)==n and all(0<=c<k for c in w) and all(w[u]!=w[v]for u,v in E)

for d in data['charts']:
    E=set.union(*verify_pages(d));n=d['n']
    A=set(range(26));S=set(range(26,36));t=tuple(d['t']);x=d['outer'];R=set(d['rim']);C=S-R
    assert n==36 and len(E)==174 and t==(3,4) and d['old_frame_n']==26
    assert E&K(A)==F
    assert len(R)==len(C)==5 and x in C
    rim={e for e in E if set(e)<=R}
    assert len(rim)==5 and all(sum(u in e for e in rim)==2 for u in R)
    assert E&K(S)==K(C)|J(C,R)|rim
    assert all(sum(edge(t0,s)in E for t0 in t)>=1 for s in S)
    N={u for u in A if edge(u,x) in E}
    assert N==set(d['contacts']) and body-N==set(d['effective'])
    assert len(d['effective'])==16 and len(N)==8
    for k in ('word_t_different','word_t_equal'):
        w=d[k];proper(w,n,E,9);assert (w[3]==w[4])==(k=='word_t_equal')
        assert all(w[x]!=w[r]for r in R)
    # If t agrees, all sleeve vertices avoid one hue and K5+C5 forces the rim
    # to use no more than three.  The rim, with alpha 2, has two matched gaps.
    # If t differs, body needs all nine hues by the rails argument.  x copies
    # one of its 16 effective non-neighbours; the sleeve rim has a gap match.
    # Those two hues differ, since x sees every rim site.
    # Rank is exactly nine: in eight, t cannot differ by the rails argument;
    # t equal would leave only seven hues for the rank-eight sleeve K5+C5.
    print('native 36/174 with an actual cross-connected conditional frame:',list(map(len,d['pages'])),x)
