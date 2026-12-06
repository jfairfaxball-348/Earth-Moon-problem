"""Independently replay three physical sparse-wire constructions."""
import itertools
import json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def ed(u,v):
    return tuple(sorted((u,v)))
def proper(c,E,n):
    assert len(c)==n and all(x in range(9)for x in c)and all(c[u]!=c[v]for u,v in E)
def pages(z,n,prefix=''):
    A=[set(map(tuple,z[prefix+f'edges_part{j}']))for j in (1,2)]
    assert not A[0]&A[1]
    for P in A:
        assert all(0<=u<v<n for u,v in P)
        G=nx.Graph();G.add_nodes_from(range(n));G.add_edges_from(P)
        ok,R=nx.check_planarity(G);assert ok;R.check_structure()
    return A[0]|A[1]
def wire(E,B,C,n,L,H,essential):
    U=set(B)
    assert H=={e for e in E if set(e)<=U}
    A=[[h for h in range(9)if all(C[v]!=h for v in range(len(C))if v not in U and ed(u,v)in E)]for u in B]
    assert A==L and all(A)
    pos={b:i for i,b in enumerate(B)}
    def feasible(J):
        return any(all(c[pos[u]]!=c[pos[v]]for u,v in J)for c in itertools.product(*A))
    assert not feasible(H)
    if essential:assert all(feasible(H-{e})for e in H)
for key,n,m in [('four-hue-path',100,585),('two-odd-wires',105,613),('odd-and-path',105,614)]:
    z=json.loads((D/(key+'.json')).read_text())
    assert z['n']==n
    E=pages(z,n);old=pages(z,n-5,'original_')
    assert len(E)==m and min(sum(u in e for e in E)for u in range(n))>=9
    proper(z['colouring9'],E,n)
    B=z['wire_bank'];H=set(map(tuple,z['wire_edges']));C=z['blocked_host_colouring9']
    assert B==list(range(n-5,n))
    proper(C,old,n-5);proper(C,{e for e in E if e[1]<n-5},n-5)
    wire(E,B,C,n,z['expected_available'],H,True)
    if key=='four-hue-path':
        q=z['allowed_transfer_sequence'];assert len(q)==len(set(q))==4
        assert z['expected_available']==[[q[0]],*[sorted(q[i:i+2])for i in range(3)],[q[-1]]]
        A=z['older_independent_bank_checks'];assert len(A)==7
        for a in A:
            V=a['bank'];c=a['blocked'][0]['colouring'];L=set(a['blocked'][0]['blocked_hues'])
            proper(c,{e for e in E if not set(e)&set(V)},n)
            assert set(itertools.combinations(V,2))<=E and len(L)>=10-len(V)
            assert all(L<={c[u]for u in range(n)if u not in V and ed(u,v)in E}for v in V)
    else:
        q=z['older_wire_certificate'];A=q['bank'];c=q['colouring']
        assert not set(A)&set(B) and len(A)==5
        proper(c,{e for e in E if not set(e)&set(A)},n)
        wire(E,A,c,n,q['available'],set(map(tuple,q['wire_edges'])),key=='odd-and-path')
    print('Verified',key,n,m)
