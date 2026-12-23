"""Exhaustive check (all ring lengths) that ring11 has no 10-colouring. Types: 1,2,a,U,4,5 (A3 = a + U)."""
import itertools, networkx as nx
T='12aU45'; adj={frozenset(p) for p in ('12','2a','2U','aU','a4','U4','45','51')}
ind=lambda s: all(frozenset(p) not in adj for p in itertools.combinations(s,2))
assert not [s for s in itertools.combinations(T,3) if ind(s)]        # independence number of an arm is 2 (types are cliques)
D=[frozenset(s) for s in itertools.combinations(T,2) if ind(s)]      # two-vertex classes; nine per arm, plus one single
OUT=set('12a'); IN=set('1aU4')                                       # types NOT adjacent to z_i in arm i / arm i+1
M=nx.MultiDiGraph()
for s,t in itertools.product(T,T):
    for x in D+[frozenset(s)]:
        for y in D+[frozenset(t)]:
            if x<=OUT and y<=IN and not('a' in x and '1' in y): M.add_edge(s,t,x=x,y=y)   # colour of z_i is x in arm i, y in arm i+1
modes=[]
for C in nx.strongly_connected_components(M):
    E=list(M.subgraph(C).edges(data=True))
    if not E: continue
    R=C<=set('12') and all('1' in d['y'] for *_,d in E)
    L=C<=set('aU4') and all('a' in d['x'] for *_,d in E)
    print('recurrent single types',sorted(C),'edges',len(E),'mode','R' if R else 'L' if L else 'NEITHER'); modes.append(R or L)
assert modes and all(modes)
for name,W,sing in (('L','aU45','aU4'),('R','125','12')):
    assert all(set(c)&set(W) for c in D+[frozenset(s) for s in sing]); print('mode',name,': W =',W,'meets every colour class')
print('LEMMA OK: every closed walk is all-L or all-R; both are killed by the long edges')
