"""Verify the private-seat gluing and project its full two-event colour relation."""
import itertools as it,json
from pathlib import Path
import networkx as nx
P=Path(__file__).resolve().parent
def e(u,v):return min(u,v),max(u,v)
def E(L):return {e(*f)for f in L}
def word(w,n,L):
    assert len(w)==n and all(0<=c<9 for c in w) and all(w[u]!=w[v]for u,v in L)
def planes(z):
    n=z['n'];P=[E(z['edges_part1']),E(z['edges_part2'])]
    assert not P[0]&P[1] and P[0]|P[1]==E(z['edges'])
    for j,F in enumerate(P):
        G=nx.PlanarEmbedding();G.set_data(dict(enumerate(z['rotations'][j])));G.check_structure()
        assert set(G)==set(range(n)) and E(G.edges())==F
    return P
a=json.loads((P/'single-panel-13-60.json').read_text())
P0=planes(a);R=a['roots'];X,Y=a['outputs'];A=P0[0]|P0[1];U=set(range(11))-set(R)
assert R==[0,1] and (X,Y)==(11,12) and len(A)==60
H=nx.Graph();H.add_nodes_from(range(11));H.add_edges_from(f for f in A if max(f)<11)
Q={u for u in H if H.degree(u)==10};Z=set(H)-Q
assert len(Q)==6 and len(Z)==5
assert len(H.subgraph(Z).edges())==5 and nx.is_connected(H.subgraph(Z)) and all(v==2 for _,v in H.subgraph(Z).degree())
assert e(R[0],X)in A and all(e(u,X)in A or e(u,Y)in A for u in U)
for j in [0,1]:
    g=nx.Graph();g.add_nodes_from(range(14));g.add_edges_from(P0[j]|E(a['marker_edges']))
    assert nx.check_planarity(g)[0]
assert E(a['marker_edges'])=={e(13,i)for i in R+[9]}
for p,w in a['patterns'].items():
    word(w,13,A);assert ''.join(str(w[u])for u in R+[X,Y])==p
assert set(a['patterns'])=={'0110','0111','0112','0120','0121','0123'}
b=json.loads((P/'two-panels-23-118.json').read_text())
L=planes(b);B=L[0]|L[1];M=b['second_name_map']
assert b['n']==23 and len(B)==118 and len(set(M))==13 and set(M)&set(range(13))=={0,1,9}
assert M[0]==0 and M[1]==1 and M[9]==9
cross=e(X,M[X]);assert tuple(b['cross_output_edge'])==cross
assert B==A|{e(M[u],M[v])for u,v in A}|{cross}
assert b['outputs']==[[X,Y],[M[X],M[Y]]]
for k,w in b['agreement_words'].items():
    word(w,23,B)
    assert ''.join('1'if w[u]==w[v]else'0'for u,v in b['outputs'])==k
assert set(b['agreement_words'])=={'00','01','10'}
word(b['nine'],23,B)
print('dual-sheet private aperture at label 9; exact-nine overlapping',b['n'],len(B),list(map(len,L)),sorted(b['agreement_words']))
