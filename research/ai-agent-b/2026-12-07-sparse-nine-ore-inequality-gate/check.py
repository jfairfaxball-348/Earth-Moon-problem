import itertools as it
import json
from pathlib import Path
import networkx as nx

def e(u,v): return tuple(sorted((u,v)))
def clique(v): return set(it.combinations(sorted(v),2))

z=json.loads(Path(__file__).with_name('control.json').read_text())
q=z['target']; n=z['n']; m=z['quotient_map']; P=[set(map(tuple,z[f'edges_part{j}'])) for j in (1,2)]
def colour(c,k,A,N):
    assert len(c)==N and set(c)==set(range(k)) and all(c[u]!=c[v] for u,v in A)
def graph(N,A):
    assert all(0<=u<v<N for u,v in A)
    G=nx.Graph(); G.add_nodes_from(range(N)); G.add_edges_from(sorted(A)); return G
assert not P[0]&P[1] and all(nx.check_planarity(graph(n,A))[0] for A in P)
assert n==38 and len(m)==n and set(m)==set(range(27))
E=set(map(tuple,q['edges']))
assert all(m[u]!=m[v] for A in P for u,v in A)
assert {e(m[u],m[v]) for A in P for u,v in A}==E and len(E)==146
colour(z['colouring9'],9,P[0]|P[1],n)
assert q['n']==27
colour(q['colouring10'],10,E,27)
D=q['ore_map']; S=set(q['ore_first']); V=set(range(9,17))
assert len(D)==17 and S and S<V
B=clique(range(9))-{(0,1)} | clique(V) | {e(0,w) for w in S} | {e(1,w) for w in V-S}
assert B==set(map(tuple,q['donor_edges'])) and len(B)==71
F=set(q['frame']); g,h=q['guard_pair']; X=set(q['indirect_centres']); A=set(q['omission_bag'])
assert F==set(range(8)) and {g,h}=={8,9} and set(D)==set(range(10,27)) and len(X)==2 and X<=F and A<=set(D)
assert E=={e(D[u],D[v]) for u,v in B}|clique(F)|{e(g,h)}|{e(w,p) for w,p in it.product((F-X)|(set(D)-A),(g,h))}|{e(u,v) for u,v in it.product(X,A)}
assert max(map(len,nx.find_cliques(graph(27,E))))==8
print('Exact-ten target 27/146 via nine-Ore donor; actual biplanar lift:',n,list(map(len,P)),'with nine colours.')
