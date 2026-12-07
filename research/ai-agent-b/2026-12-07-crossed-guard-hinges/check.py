"""Verify all literal constructions and both guarded replacements."""
import itertools as it
import json
import runpy
from pathlib import Path
import networkx as nx
d=Path(__file__).resolve().parent
g=d.parent/'2026-12-07-shared-rectangle'
helper=runpy.run_path(str(g/'check.py'))
edge,edges,rotation,colour=(helper[x] for x in ('uv','edges','rotation','colour'))
rect=json.loads((g/'control.json').read_text())
def verify_step(old,t,base):
    s,a,b=t['star'];assert 4<=s<10 and {a,b} in ({0,1},{2,3})
    removed={edge(s,a),edge(s,b)}
    assert removed<=old
    R=t['n'];assert R==base+11
    T=edges(t['edges'],R)
    assert {e for e in T if e[1]<base}==old-removed
    D=set(range(base,R));G=nx.Graph();G.add_nodes_from(D);G.add_edges_from(e for e in T if set(e)<=D)
    K={u for u in D if G.degree(u)==10};C=G.subgraph(D-K)
    assert len(K)==6 and len(C)==5 and nx.is_connected(C) and set(dict(C.degree()).values())=={2}
    X={v for u,v in T if u==s and v in D}
    cross={e for e in T if e[0]<base<=e[1]}
    assert len(X)==6 and cross==set(it.product((s,),X))|set(it.product((a,b),D-X))
    colour(t['colouring10'],R,10,T)
    return T
def verify(z):
    t=z['target'];N=t['n'];n=z['n'];assert N==43
    P=[edges(z[f'edges_part{i}'],n)for i in (1,2)];assert not P[0]&P[1]
    for W in P:rotation(n,W)
    E=P[0]|P[1];assert len(E)==241;colour(z['colouring9'],n,9,E)
    M=z['quotient_map'];assert len(M)==n and set(M)==set(range(N))
    t1=t['parent']
    T=verify_step(verify_step(edges(rect['abstract_edges'],21),t1,21),t,32)
    assert len(T)==241 and {edge(M[u],M[v])for u,v in E}==T
    Q=nx.Graph(sorted(T));assert max(map(len,nx.find_cliques(Q)))==8
    A={u for u in range(4)}
    for S in (A,set(t1['star']),set(t['star'])):
        assert nx.is_forest(Q.subgraph(S))
        assert not nx.is_connected(Q.subgraph(set(range(N))-S))
    G=z['phase_groups'];assert all(len(a)>1 and len({M[u]for u in a})==1 for a in G)
    S=z['phase_projection'];k=0
    for bs,word in S.items():
        if isinstance(word,list):
            colour(word,n,9,E);k+=1;assert bs==''.join(str(int(len({word[u]for u in L})==1))for L in G)
    assert not isinstance(S.get('1'*len(G)),list)
    cross=set(t1['star'][1:])!=set(t['star'][1:])
    if cross:
        for i,s in enumerate((t1,t)):
            LR=set(s['star'][1:])
            U=range(10,21);V=range(21+11*i,32+11*i)
            L=[(u,v)for u,v in it.product(U,V)if set(Q[u])&set(Q[v])==LR]
            assert L
    print(f'Verified {"crossed" if cross else "shared"} hinges: {n}/241, pages {list(map(len,P))}, 43/241 exact-ten quotient, {k} literal phases')
for z in json.loads((d/'controls.json').read_text()):
    verify(z)
