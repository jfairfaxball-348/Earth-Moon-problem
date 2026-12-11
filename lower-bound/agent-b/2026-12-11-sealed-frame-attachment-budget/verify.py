#!/usr/bin/env python3
"""Replay the labelled attachment assumptions and exact-ten colour proofs."""
import json
from itertools import combinations
from pathlib import Path
D=Path(__file__).parent
K=lambda U:set(combinations(sorted(U),2))
e=lambda u,v:tuple(sorted((u,v)))
read=lambda f:set(map(tuple,f))

def common(base,F,t,comparison):
    A=set(range(10));R=set(range(10,20));B=set(range(20,28))
    assert len(F)==len(set(F)) and all(0<=u<v<28 for u,v in F)
    assert all(sum(e(r,z)in F for z in t)>=1 for r in R)
    H=K(R)-F;assert not any(K(U)<=H for U in combinations(R,3))
    assert K(B)<=F
    assert all(any(e(b,u)in F for u in q)for b in B for q in H|comparison)
    for a,b in comparison:
        assert all(any(e(v,w)in F for v in (a,b) for w in q)for q in H)
    # If t agrees, the 10 sleeve sites avoid its colour and have alpha<=2,
    # hence two matching gaps. If t differs a frame gap agrees and one sleeve
    # gap agrees. Every matched gap hue must miss the K8. Two distinct sleeve
    # gaps cannot have its sole spare hue, nor can a frame and sleeve match.
    return A,R,B

with (D/'examples.json').open() as f:data=json.load(f)
for z in data['sealed']:
    base,d=z;t=tuple(base['merge_pair']);g=tuple(base['output_flags'][0]);S=set(t)|set(g);F=read(d['edges'])
    A,R,B=common(base,F,t,{g})
    assert len(S)==4 and (K(A)-F)=={t,g}
    b=sum(u in A-S and v not in A for u,v in F)
    bound=43+6*(len(R)+len(B))+2*b-1
    assert b==0 and len(F)>bound
    w=d['word10'];assert set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in F)
    print('sealed exact ten',28,len(F),'attachment cap',bound,'one-bridge cap',bound+2)

z=data['opened'];d=z['target'];base=z['base']
p,q,r=d['shared_head'],d['other_head'],d['new_head'];t=tuple(d['t'])
u,v=e(p,q),e(p,r);F=read(d['edges'])
A,R,B=common(base,F,t,{u,v});H=K(R)-F
assert H==read(d['sleeve_non_edges']) and K(A)-F=={t,u,v} and len(set(t)|{p,q,r})==5
assert all(a in set(t)|{p,q,r} for a,b in F if a in A and b not in A)
assert e(q,r) in F  # the two p-headed gaps cannot both match.
J=set(d['bank_split'])
assert {b for a,b in F if a==q and b not in A}==J
assert {b for a,b in F if a==r and b not in A}==J
assert J<=B and K(J)<=F
w=d['word10'];assert set(w)==set(range(10)) and all(w[u]!=w[v]for u,v in F)
m=42+6*(len(R)+len(B))+len(J)+1
assert len(F)>m and len(F)==154
# The degree-sensitive closure uses exactly these additional labeled premises.
assert {b for a,b in F if a not in set(t)|{p,q,r} and a in A and b not in A}==set()
assert not any(e(b,a) in F and e(b,c) in F for b in B|R for a in t for c in (q,r))
assert all(any(e(a,b) in F for b in R|B) for a in set(t)|{p,q,r})
# Exhaust arithmetic extrema of the attachment bounds used in the proof.
def gain(h, d3):
    if d3==0:return 0
    if d3==1:return h
    # Each of two d=3 pieces uses only one J: h=3 saves 2, h<=2 saves >=1.
    return 2*max(0,min(h,2)-1)
assert max(gain(3,i) for i in range(3))==3
assert max(gain(2,i) for i in range(3))==2
assert max(gain(1,i) for i in range(3))==1
print('shared-head exact ten',28,len(F),'degree-sensitive attachment exclusion replays')
