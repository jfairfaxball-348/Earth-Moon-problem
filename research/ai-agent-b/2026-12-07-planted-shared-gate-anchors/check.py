"""Replay physical overlaps and the local gate colour arguments."""
import itertools as it
import json
from pathlib import Path
import sys
import networkx as nx
from check_gate import e,clique,graph_of_donor

def check(f):
    z=json.loads(f.read_text());q=z['target'];P=[set(map(tuple,z['edges_part'+str(j)]))for j in (1,2)];M=z['quotient_map']
    E=set(map(tuple,q['edges']));V=z['colouring9'];C=q['colouring10'];n=q['n']
    assert not P[0]&P[1] and len(M)==len(V)==z['n'] and set(M)==set(range(n))
    assert E=={e(M[u],M[v])for W in P for u,v in W}
    assert len(C)==n and len(set(C))==10 and all(C[u]!=C[v]for u,v in E)
    for W in P:
        G=nx.Graph();G.add_nodes_from(range(z['n']));G.add_edges_from(W)
        b,R=nx.check_planarity(G);assert b;R.check_structure()
        assert all(V[u]!=V[v]for u,v in W)
    T=q['ladder'];star=bool(q.get('root_holes'));groups=[]
    if star:
        holes=set(map(tuple,q['root_holes']));assert {e(*g['terminal'])for g in T[1:]}==holes
    else:
        assert e(*T[0]['terminal'])==e(*T[1]['terminal']);holes={e(*T[0]['terminal'])}
    for i,g in enumerate(T):
        gs=g['guards'];assert e(*gs)in E;S=set(g['frame']);t=g['terminal']
        if i==0:
            assert len(S)==8 and holes<=clique(S)and not holes&E
            assert clique(S)-holes<=E
            U=S
        else:
            assert len(S)==7 and not set(t)&S
            W=set(g['first']);assert W and W<S
            F=clique(S)|{e(t[0],u)for u in W}|{e(t[1],u)for u in S-W}
            A=g['expanded_edge']
            if A:
                assert not star and e(*A)==e(*T[i+1]['terminal']) and e(*A)not in E
                F.remove(e(*A))
            else:assert star or i==len(T)-1
            assert F<=E
            U=S|set(t)
        assert set(g['covered'])==U
        D0=set()
        for p,D in zip(gs,g['donors'],strict=True):
            assert p==D['guard'];W,F=graph_of_donor(D);assert F<=E and not W&U
            assert all(e(p,u)in E or all(e(p,v)in E or e(u,v)in E for v in W)for u in U)
            D0|=W
        groups.append(D0)
    assert set(map(tuple,q['actual_crossings']))<=E
    A=[]
    for info in q['gate_shared_anchors']:
        i,j=info['gates'];u=info['label']
        assert u in groups[i]&groups[j]
        assert M.count(u)==1
        A.append(u)
    assert sorted(z['literal_shared_anchors'])==sorted(A)
    if star:
        assert 'stem_embedding'in z
        D0={int(w):x for w,x in z['stem_embedding'].items()}
        assert set(D0)==set(range(24)) and all(M[x]==w for w,x in D0.items())
        T0=json.loads((Path(__file__).resolve().parent/'stem-pages.json').read_text())
        j0=z['stem_flip'];assert j0 in (0,1)
        assert all(e(D0[u],D0[v])in P[j^j0]for j,W in enumerate(T0)for u,v in W)
    print(f.name,n,len(E),'physical',z['n'],list(map(len,P)),'actual shared anchors',A)

if __name__=='__main__':
    for f in map(Path,sys.argv[1:]):check(f)
