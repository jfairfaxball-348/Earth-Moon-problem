"""Check native whole-three-palette mismatch and held words on both layers."""
from pathlib import Path
from itertools import combinations,product,permutations
import json
from rotation_replay import edge,verify_pages
A={0};L={1,2,3};R={4,5,6};H={7,8,9};Z=[10,11,12,13,14];I=H|set(Z)
def K(U):return set(combinations(sorted(U),2))
def join(U,V):return {edge(u,v)for u,v in product(U,V)}
base=K(A|L)|K(A|R)|K(H)|join(H,Z)|join(A,I)|{edge(u,v)for u,v in zip(Z,Z[1:]+Z[:1])}
P0={'0':[4,5,6],'1':[1,4,5],'2':[1,2,4]}
def proper(w,F,k):
    assert len(w)==15 and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in F)
for d in json.loads(Path(__file__).with_name('certificate-triples.json').read_text()):
    P=verify_pages(d);F=P[0]|P[1];R0=set(d['right_shell']);L0=I-R0
    assert d['n']==15 and len(F)==67 and F==base|join(L,L0)|join(R,R0)
    assert L0&H and R0&H
    # Equal old palettes forbid the same four hues at every shell site.
    # Unequal palettes let the two same-role hub choices spend one hue
    # unavailable in the opposite role, plus a third shared available
    # colour. Each pentagon vertex then has at least three choices.
    assert set(d['after'])==set(P0)
    for m,w in d['after'].items():
        proper(w,F,9);assert w[:7]==[0,1,2,3]+P0[m]
    ev=tuple(d['held']);assert ev in F and set(ev)<=set(Z)
    assert set(d['before'])=={''.join(map(str,v))for v in permutations([1,2,3])}
    for m,w in d['before'].items():
        proper(w,F-{ev},9);assert w[:7]==[0,1,2,3]+list(map(int,m)) and w[ev[0]]==w[ev[1]]
    assert any(K((A|L)|set(T))<=F for T in combinations(sorted(L0),4))
    proper(d['word8'],F,8)
    print('15/67 unordered triple comparator: all six permutations killed, all unequal intersection sizes checked, rank eight')
