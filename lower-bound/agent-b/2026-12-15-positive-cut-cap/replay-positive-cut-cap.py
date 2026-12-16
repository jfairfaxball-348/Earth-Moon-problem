"""Replay a native unconditional positive colour demand from a cut-nine-critical donor."""
from pathlib import Path
from itertools import combinations
import json,networkx as nx
R=Path(__file__).resolve().parent;S=R.parent/'2026-12-15-critical-ternary-carriers'
def load(p):return json.loads(p.read_text())
def e(a,b):return tuple(sorted((a,b)))
def es(q):return set(map(tuple,q))
A=load(S/'critical-donor-17.json');F=es(A['edges']);d=load(R/'native-eight-cut-positive-cap.json')
P=list(map(es,d['pages']));E=es(d['edges']);n=d['n'];u=d['apex'];D=es(d['missing']);H=F-D
assert n==18 and u==17 and len(D)==8 and D<=F
assert E==H|{(v,u)for v in range(17)} and E==P[0]|P[1]and not P[0]&P[1]
assert len(E)==91 and list(map(len,P))==[45,46]
for j,p in enumerate(P):
 B=nx.PlanarEmbedding();B.set_data(dict(enumerate(d['rot'][j])));B.check_structure()
 assert {e(a,b)for a,b in B.edges}==p
assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))==7
w=d['word8'];assert len(w)==n and all(0<=c<8 for c in w)and all(w[a]!=w[b]for a,b in E)
# Two intact six-cliques in the body each use all six hues in a
# hypothetical six-colouring. Anchor 2 can copy only 5 and 12,
# which are adjacent. Thus the body requires seven and the cap eight.
L=set(range(3,9));Q=set(range(10,17))-{15}
assert set(combinations(sorted(L),2))|set(combinations(sorted(Q),2))<=H
assert {v for v in L if e(2,v)not in H}=={5} and {v for v in Q if e(2,v)not in H}=={12}
assert (5,12)in H
# At ambient nine, the body loses the literal apex colour. If none
# of its missing edges were equal, F would accept an eight-colouring.
# Each alone can be equal: reuse its literal deletion word from F.
W={tuple(p):w+[8]for p,w in load(S/'donor82-deletions.json')if tuple(p)in D}
assert set(W)==D
for p,v in W.items():
 assert len(v)==n and all(0<=x<9 for x in v)and all(v[a]!=v[b]for a,b in E)
 assert {f for f in D if v[f[0]]==v[f[1]]}=={p}
print('18/91 [45+46] K8-free exact-eight cap, eight possible singleton demands')
