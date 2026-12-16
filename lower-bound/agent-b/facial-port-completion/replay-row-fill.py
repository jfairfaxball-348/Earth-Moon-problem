"""Replay the native eight-chord extension and its robust colourings."""
import runpy
from itertools import combinations
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
Y=runpy.run_path(str(P/'replay-native-ports.py')); read=Y['read']; check=Y['check']
G=read('row-frontier');H=read('row-filled')
Q,F=check(G); R,_=check(H); E=set.union(*Q); S=set.union(*R)
assert list(map(len,R))==[153,154] and all(q<=r for q,r in zip(Q,R))
assert len(E)==299 and len(S)==307
ports=read('four-port-glue-54')['ports']
assert all(len(f) in (3,4) and len(set(f))==len(f) for fs in F for f in fs)
choices=[[{tuple(sorted(e)) for e in combinations(f,2)}-E for f in fs] for fs in F]
U=set().union(*(x for fs in choices for x in fs))
U={e for e in U if not set(e)<=set(ports)}
assert len(U)==12 and U==set(map(tuple,H['robust_chords']))
assert S-E==set(map(tuple,H['filling']))<=U
for i in range(2):
    D=R[i]-Q[i]
    assert all(any(e in c for c in choices[i]) for e in D)
    assert all(len(D&c)<=1 for c in choices[i])
assert max(map(len,nx.find_cliques(nx.Graph(S))))<=7
for p,a,b in zip(((0,1,2,0),(0,1,2,2),(0,1,2,3)),H['patterns9'],H['robust_words']):
    assert tuple(a[u] for u in ports)==tuple(b[u] for u in ports)==p
    for w in (a,b):
        assert len(w)==H['n'] and all(0<=h<9 for h in w)
        assert all(w[u]!=w[v] for u,v in E|U)
print("Native 54/307 [153+154]; all three patterns survive the 311-edge chord union.")
