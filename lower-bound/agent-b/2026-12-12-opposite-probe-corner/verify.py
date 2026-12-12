"""Standard-library replay of the exact opposite-probe frame obstruction."""
from itertools import combinations, permutations
from pathlib import Path
from functools import lru_cache
import json
from rotation_replay import edge,verify_pages

@lru_cache(None)
def triangles(S):
    # All triangulations of the polygon in the given, fixed cyclic order.
    if len(S)==2:return [frozenset({edge(*S)})]
    a,b=S[0],S[-1]
    return [A|B|{edge(a,b)} for j in range(1,len(S)-1)
            for A in triangles(S[:j+1]) for B in triangles(S[j:])]

def crossings(order):
    return [(edge(a,c),edge(b,d))for a,b,c,d in combinations(order,4)]

V=tuple(range(7));K=frozenset(combinations(V,2));L=triangles(V)
assert len(L)==42 and len(set(L))==42 and all(len(T)==11 for T in L)
X=list(map(crossings,((0,*s)for s in permutations(range(1,7))if s[0]<s[-1])))
assert len(X)==360
assert all(all(any(e in K-T and f in K-T for e,f in W)for W in X)for T in L)
# Positive sharpness: delete just one additional core edge and both full
# opposite stars can be simultaneously present with complete labelled rotations.
d=json.loads(Path(__file__).with_name('control.json').read_text())
A,B=verify_pages(d)
assert K-(A|B)=={tuple(d['core_missing'])}
assert len(A|B)==34
assert {x for x in V if edge(7,x) in A}==set(V) and all(8 not in f for f in A)
assert {x for x in V if edge(8,x) in B}==set(V) and all(7 not in f for f in B)
print('42 fixed polygon triangulations × 360 cyclic orders exclude two outerplanes of K7.')
print('Sharp control: two actual isolated-opposite poles over K7-minus-one-edge, 9/34.')
