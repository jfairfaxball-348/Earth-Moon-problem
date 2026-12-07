import itertools as it
import json
from pathlib import Path
import networkx as nx

P=Path(__file__).parent
def edge(u,v):
    return tuple(sorted((u,v)))

def main():
    z=json.loads((P/'control.json').read_text())
    q=z['target'];p=json.loads((P.parent/'2026-12-07-drop-directly-guarded-donors'/'control-47.json').read_text())['target']
    L=q['old_labels'];E=set(map(tuple,q['edges']));A={edge(L[u],L[v])for u,v in E}
    M=p['old_labels'];F={edge(M[u],M[v])for u,v in p['edges']}
    src=[s for s in p['remaining_sources']if s['frame_centres']==[5,10]]
    assert len(src)==1
    B=set(src[0]['clique']+src[0]['pentagon'])
    assert len(B)==11 and L==sorted(set(M)-B)
    assert A=={e for e in F if not (set(e)&B)}|{(0,5),(0,10)}
    assert A-F=={(0,5),(0,10)}
    r=set(q['regulator_old_labels'])
    W=set(map(tuple,q['frame_old_edges']))
    assert r==set(range(5)) and W==set(map(tuple,p['frame_old_edges']))
    assert all(edge(a,b)in A for a,b in it.combinations(sorted(r),2))
    assert W<=(A&F)
    active=set()
    for s in q['remaining_sources']:
        D=set(s['clique']+s['pentagon'])
        assert len(D)==11 and D.isdisjoint(B)
        for x in s['demanding_centres']:
            assert all(edge(y,x)in A or all(edge(y,v)in A for v in D if edge(x,v)not in A)for y in r)
            active.add(x)
    for x in {a for e in W for a in e}-active:
        assert all(edge(x,y)in A for y in r)
    # The remaining cores and donor contacts are inherited. All centres
    # exclude the five regulator colours and the same frame needs five.
    assert q['n']==36 and len(E)==199
    assert len(q['colouring10'])==36 and set(q['colouring10'])==set(range(10))
    assert all(q['colouring10'][u]!=q['colouring10'][v]for u,v in E)
    assert max(map(len,nx.find_cliques(nx.Graph(sorted(E)))))<9
    n=z['n'];L=z['quotient_map'];c=z['colouring9']
    P0=[set(map(tuple,z['edges_part'+str(i)]))for i in (1,2)]
    assert n==42 and len(c)==n and set(c)==set(range(9))
    assert not P0[0]&P0[1] and list(map(len,P0))==[99,100]
    assert E=={edge(L[u],L[v])for u,v in set.union(*P0)}
    for J in P0:
        G=nx.Graph()
        G.add_nodes_from(range(n))
        G.add_edges_from(J)
        ok,em=nx.check_planarity(G)
        assert ok
        em.check_structure()
        assert all(c[u]!=c[v]for u,v in J)
    print('Both replacement contacts, exact-ten image and literal 42-label lift verified.')
if __name__=='__main__':
    main()
