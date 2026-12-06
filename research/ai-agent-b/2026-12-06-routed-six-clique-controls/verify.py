"""Independent verification of the two labelled graphs. Requires NetworkX."""
import itertools
import json
from pathlib import Path
import networkx as nx

D=Path(__file__).parent
def edge(u,v):
    return tuple(sorted((u,v)))
def pairs(U):
    return {edge(u,v)for u,v in itertools.combinations(U,2)}
def colour(c,E,n):
    assert len(c)==n and all(x in range(9)for x in c)and all(c[u]!=c[v]for u,v in E)
def blocked(E,B,C,H):
    assert len(set(H))==10-len(B) and pairs(B)<=E
    for b in B:
        assert set(H)<={C[u]for u in range(len(C))if u not in B and edge(u,b)in E}
for name,n,m in [('corridor',79,461),('selective',83,485)]:
    g=json.loads((D/(name+'.json')).read_text())
    assert g['n']==n
    P=[]
    for k in (1,2):
        Y=list(map(tuple,g['edges_part'+str(k)]))
        assert len(set(Y))==len(Y) and all(0<=u<v<n for u,v in Y)
        A=nx.Graph()
        A.add_nodes_from(range(n));A.add_edges_from(Y)
        ok,R=nx.check_planarity(A)
        assert ok and nx.is_connected(A)
        R.check_structure()
        P.append(set(Y))
    E=P[0]|P[1]
    assert not P[0]&P[1] and len(E)==m and min(sum(u in e for e in E)for u in range(n))>=9
    colour(g['colouring9'],E,n)
    assert len(g['donors'])==4
    for d in g['donors']:
        U,B=d['ring'],d['bank']
        assert len(set(U+B))==11 and len(U)==5 and len(B)==6
        assert (pairs(B)|{edge(u,v)for u,v in zip(U,U[1:]+U[:1])}|{edge(u,v)for u in U for v in B})<=E
    for U,B,q in zip(g['port_sets'],g['bank_sets'],g['bank_necessity']):
        assert len(U)==7 and len(B)==3 and q['result']=='SAT'
        C=q['rainbow']
        colour(C,{e for e in E if not set(e)&set(B)},n)
        assert len({C[u]for u in U})==7
        blocked(E,B,C,{C[u]for u in U})
    B=g['routed_bank'];C=g['blocked_host_colouring9']
    assert B==list(range(n-6,n))
    colour(C,{e for e in E if e[1]<n-6},n-6)
    blocked(E,B,C,g['routed_hues'])
    if name=='selective':
        B=g['inherited_selective_bank'];C=g['inherited_selective_colouring']
        U=g['inherited_selective_ports'];H={C[u]for u in U}
        colour(C,{e for e in E if not set(e)&set(B)},n)
        assert len(H)==6 and C[50]==C[70] and len(B)==4
        blocked(E,B,C,H)
    else:
        checks=json.loads((D/'joint.json').read_text());assert len(checks)==8
        for q in checks:
            p=list(range(n))
            def rep(u):
                while p[u]!=u:u=p[u]
                return u
            I=set()
            for U,(u,v),c in zip(g['port_sets'],q['repeats'],q['marginals']):
                C=c['colouring9'];assert c['result']=='SAT'
                colour(C,E,n);assert u in U and v in U and C[u]==C[v] and len({C[w]for w in U})==6
                p[rep(v)]=rep(u);I|=pairs(U)-{edge(u,v)}
            F={edge(rep(u),rep(v))for u,v in E|I}
            if 'clique'in q['quotient']:
                W=[rep(u)for u in q['quotient']['clique']]
                assert len(W)==len(set(W))==10 and pairs(W)<=F
            else:assert q['quotient']['collision'] and any(u==v for u,v in F)
    print(f'Checked {name}: {n} vertices, {m} edges, two planar pages and a full 9-core.')
