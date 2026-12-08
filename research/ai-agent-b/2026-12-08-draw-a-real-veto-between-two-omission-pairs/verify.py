"""Verify the exact activation relation, rank and literal planar sheets."""
import itertools as it
import json
from pathlib import Path
import networkx as nx

ROOT = Path(__file__).parent
A = json.loads((ROOT/'source-alpha3-28-145.json').read_text())
B = json.loads((ROOT/'native-pair-veto-28-146.json').read_text())
def edge(u,v):
    return tuple(sorted((u,v)))
def es(L):
    return {edge(*x) for x in L}
def word(w,k,L,n):
    assert len(w)==n and all(0<=c<k for c in w)
    assert all(w[u]!=w[v] for u,v in L)
def native(q,P):
    n=q['n']
    S=[es(x) for x in P];E=S[0]|S[1]
    assert not S[0]&S[1] and E==es(q['edges'])
    for j,U in enumerate(S):
        G=nx.Graph(U);G.add_nodes_from(range(n))
        ok,R=nx.check_planarity(G);assert ok;R.check_structure()
        W=nx.PlanarEmbedding();W.set_data(dict(enumerate(q['rotations'][j])));W.check_structure()
        assert es(W.edges)==U
    return E
U=native(A,A['pages']);V=native(B,[B[f'edges_part{i}']for i in (1,2)])
n=A['n'];assert B['n']==n==28 and len(U)==145 and len(V)==146
P=A['names'];assert P==B['ports']==[24,25,26,27]
a,b,c,d=P
assert V==U|{(a,d)} and (a,d) not in U and B['actual_veto']==[a,d]
D={x for x in range(n)if x not in P};J=es(A['donor'])
assert D==set(range(24)) and J=={e for e in U if set(e)<=D}
assert all(any(edge(u,v)in J for u,v in it.combinations(S,2))for S in it.combinations(D,4))
assert any(all(edge(u,v)not in J for u,v in it.combinations(S,2))for S in it.combinations(D,3))
assert not U & es(it.combinations(P,2))
for pair,O0 in zip((P[:2],P[2:]),A['omissions']):
    O={u for u in D if all(edge(u,v)not in U for v in pair)}
    assert O==set(O0) and len(O)==7 and all(edge(u,v)in J for u,v in it.combinations(O,2))
# If both agreeing pairs use different colours, the two omissions
# allow at most one donor vertex each in those colours. The other
# seven colours cover at most 21 donor vertices, fewer than 24.
assert 2 + 7*3 < len(D)
# If both agreeing pairs use the same colour, the real (a,d) edge fails.
def patterns(k):
    if not k:return [()]
    return [z+(i,)for z in patterns(k-1)for i in range(max(z,default=-1)+2)]
expected={''.join(map(str,x)) for x in patterns(4)
          if x[0]!=x[3] and not (x[0]==x[1] and x[2]==x[3])}
assert set(B['allowed'])==expected and len(expected)==9
for x,w in B['allowed'].items():
    word(w,9,V,n);assert ''.join(str(w[u])for u in P)==x
assert any(x[0]==x[1] for x in expected) and any(x[2]==x[3] for x in expected)
word(B['eight'],8,V,n);assert 7*3 < len(D)
print('28/146: exact eight, sheets 71+75; exact nine-colour boundary support')
print('both individual pair agreements extend; simultaneous agreement is impossible')
