"""Replay physical and abstract parts separately."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx

P=Path(__file__).resolve().parent
D=P.parent/'2026-12-07-split-equal-regulator-anchors'
M=runpy.run_path(str(D/'check.py'))
edge=M['edge'];ore=M['ore'];drawing=M['drawing']

def equality_interface(q,E):
    V=q['frame'];t=q['normal_guard'];x,y=q['equal_ports']
    F=ore(V,q['frame_ore']);assert F==set(map(tuple,q['frame_edges']))
    D=set(map(tuple,q['equality_source_edges']));H={e for e in D if max(e)<15}
    A=[{u for u in range(8,15)if (i,u) in H} for i in (0,1)]
    assert H==ore(list(range(15)),A)
    assert D-H==set(it.product(range(15),(15,16)))
    phi=q['equality_source_map'];assert phi[15:]==[x,y]
    assert set(q['shared_frame_anchors'])==set(V)&set(phi)
    R=set(map(tuple,q['split_guard_contacts']))
    assert len(R)==len(V)and {u for u,v in R}=={x,y}and {v for u,v in R}==set(V)
    assert E==F|R|{edge(t,u)for u in [x,y,*V]}|{edge(phi[u],phi[v])for u,v in D}

def main():
    M['main']()
    for n,a,b in [(30,36,[81,84]),(31,37,[84,86])]:
        z=json.loads((P/f'folded-{n}.json').read_text())
        assert z['n']==a and list(map(len,[z['edges_part1'],z['edges_part2']]))==b
        q,E=drawing(z)
        parent=json.loads((D/f'control-{n}.json').read_text())['target']
        assert q==parent
    z=json.loads((P/'alternate-31.json').read_text())
    assert z['n']==37 and len(z['edges_part1'])==len(z['edges_part2'])==85
    q,E=drawing(z);assert q['n']==31 and len(E)==170
    equality_interface(q,E)
    G=nx.Graph(sorted(E));assert nx.node_connectivity(G)==4
    cuts={frozenset(s)for s in nx.all_node_cuts(G)}
    assert cuts=={frozenset((1,2,5,13)),frozenset((1,2,18,19))}
    x,y=q['equal_ports'];assert (x,y)==(1,2) and (1,2) not in E
    sides=[]
    for S in sorted(cuts,key=sorted):
        A,B=nx.connected_components(G.subgraph(set(G)-S))
        assert G.subgraph(S).number_of_edges()==(5 if 5 in S else 4)
        O=set(it.combinations(sorted(S),2))-E
        assert O==({(1,2)} if 5 in S else {(1,2),(18,19)})
        # Both planar completions could in principle share an auxiliary
        # edge. Here every internal fill is individually forbidden.
        for u,v in O:
            H=set(G[u])&set(G[v]);assert max(map(len,nx.find_cliques(G.subgraph(H))))>=7
        W=set(it.combinations(sorted(S),2))-O
        cycles=[]
        for k in range(3,5):
            for Q in it.permutations(S,k):
                C={edge(Q[i-1],Q[i])for i in range(k)}
                if C<=W:cycles.append(C)
        assert all(A0&B0 for A0,B0 in it.combinations(cycles,2))
        sides.append({edge(u,v)for u,v in it.product(A,B)})
    assert len(sides[0]&sides[1])==84
    print('Equal-port blocker and both four-label completion cuts replayed.')

if __name__=='__main__':main()
