"""Check the literal two-stage rank-preserving Ore attachment."""
import json
from pathlib import Path
from itertools import combinations,product
from rotation_replay import verify_pages,edge
K=lambda U:set(combinations(sorted(U),2))
D=json.loads(Path(__file__).with_name('graph.json').read_text())
P=verify_pages(D);F=P[0]|P[1];s=D['source'];Q=verify_pages(s);G=Q[0]|Q[1]
A={13,14};V=set(range(13));U0=set(range(7,13))
H=(K(range(7))-{(0,1)})|K(U0)|{(0,u)for u in (7,8)}|{(1,u)for u in (9,10,11,12)}
assert s['n']==15 and len(G)==68 and A==set(D['anchor']) and G==H|K(A)|{edge(a,v)for a,v in product(A,V)}
# The Ore pair in H forces 0=1 under a six-word on the edge-side.
# Its fresh 6-clique then loses the hue on the entire clique.
u,v=D['port'];e=tuple(D['dropped']);N=set(D['new']);S=set(D['split_sites']);T=N-S
assert edge(u,v)==e and e in H and N==set(range(15,21)) and S and T
M=(G-{e})|K(N)|{edge(u,z)for z in S}|{edge(v,z)for z in T}|{edge(a,z)for a,z in product(A,N)}
assert F==M and D['n']==21 and len(F)==100
# Any six-colour word on the inherited body without e must give
# equal colours to u,v because the earlier body needs seven.
# The new physical 6-clique would then have only five colours.
# Both old named sites are real adjacent universals.
w=D['word9'];assert len(w)==21 and all(0<=z<9 for z in w)and all(w[u]!=w[v]for u,v in F)
print('native 21/100 rank-nine donor, true second Ore replacement with two old universal names')
