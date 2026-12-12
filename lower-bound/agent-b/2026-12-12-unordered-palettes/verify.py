"""Literal unordered palette mismatch, independently checked by edge sets and rotations."""
from pathlib import Path
from itertools import combinations,product
import json
from rotation_replay import edge,verify_pages
A={0,1};L={2,3};R={4,5};H={6,7,8};Z=[9,10,11,12,13];I=H|set(Z)
def K(U):return set(combinations(sorted(U),2))
def join(U,V):return {edge(u,v)for u,v in product(U,V)}
base=K(A|L)|K(A|R)|K(H)|join(H,Z)|join(A,I)|{edge(u,v)for u,v in zip(Z,Z[1:]+Z[:1])}
P0={ 'disjoint':[4,5], '23left':[2,4], '33left':[3,4], '24right':[4,2], '34right':[4,3] }
B0={ 'straight':[2,3], 'crossed':[3,2] }
def proper(w,F,k):
    assert len(w)==14 and set(w)<=set(range(k)) and all(w[u]!=w[v]for u,v in F)
for d in json.loads(Path(__file__).with_name('certificate.json').read_text()):
    P=verify_pages(d);F=P[0]|P[1];R0=set(d['right_shell']);L0=I-R0
    assert d['n']==14 and len(F)==66 and F==base|join(L,L0)|join(R,R0)
    # Each literal K4 gives four different names on a,b and its pair.
    # Equal unordered pairs remove the same four names from all sites
    # of the six-chromatic private K3 joined to a pentagon.
    # Against unequal pairs, each side's allowed set of five has a
    # colour missing from the other. Use those on opposite-role hubs,
    # one common available hue on the remaining hub. All pentagon sites
    # have at least three names remaining, and a cycle is 3-choosable.
    assert L0&H and R0&H
    assert set(d['after'])==set(P0)
    for m,w in d['after'].items():
        proper(w,F,9);assert w[:6]==[0,1,2,3]+P0[m]
    ev=tuple(d['held']);assert ev in F and set(ev)<=set(Z)
    assert set(d['before'])==set(B0)
    for m,w in d['before'].items():
        proper(w,F-{ev},9);assert w[:6]==[0,1,2,3]+B0[m] and w[ev[0]]==w[ev[1]]
    # An actual K5 joined to C5 (anchors + shell hubs + rim) needs 8.
    assert all(edge(a,b)in F for a,b in product(A|H,set(Z)))
    proper(d['word8'],F,8)
    print(f'14/66 unordered comparator: exact five allowed modes, two held-edge colour witnesses and rank eight')
