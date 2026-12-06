"""Check anchored and cross-bank triangle certificates on literal planar drawings."""
import itertools,json
from pathlib import Path
import networkx as nx
D=Path(__file__).parent
def ed(u,v):return tuple(sorted((u,v)))
def pairs(U):return {ed(u,v)for u,v in itertools.combinations(U,2)}
def norm(C):
    A={}
    return tuple(A.setdefault(x,len(A))for x in C)
def proper(C,E,n):
    assert len(C)==n and all(x in range(9)for x in C)and all(C[u]!=C[v]for u,v in E)
def real(z):
    P=[set(map(tuple,z[f'edges_part{i}']))for i in (1,2)];n=z['n']
    assert not P[0]&P[1]and all(nx.check_planarity(nx.Graph(sorted(E)))[0]for E in P)
    E=P[0]|P[1];assert min(sum(u in e for e in E)for u in range(n))>=9
    proper(z['colouring9'],E,n)
    return E
for name,minimum in [('anchor-95',24),('anchor-odd-wire',15)]:
    z=json.loads((D/(name+'.json')).read_text());n=z['n'];E=real(z)
    A=z['triangle'];T=z['shared_six_chromatic_support'];R=T[:5];J=T[5:]
    assert len(set(A+T))==11 and len(J)==3 and len(R)==5
    assert (pairs(A+J)|{ed(u,v)for u,v in zip(R,R[1:]+R[:1])}|{ed(u,v)for u in A+J for v in R})<=E
    E0=set(map(tuple,z['host_edges'][0]+z['host_edges'][1]));F={e for e in E if not set(e)&set(A)}
    profiles=[]
    for q in z['checked_live_palettes']:
        c=q['palette'];proper(c,E0,n);proper(c,F,n)
        C={c[v]for v in T};assert len(C)==6
        H=set(q['removed_spare']);assert H and not H&C
        assert all(H<={c[v]for v in range(n)if v not in A and ed(u,v)in E}for u in A)
        profiles.append(norm(c))
    assert len(profiles)==len(set(profiles))>=minimum
    if name=='anchor-odd-wire':
        q=z['older_wire_certificate'];B=q['bank'];C=q['colouring'];H=set(map(tuple,q['wire_edges']))
        assert len(set(B))==5 and not set(B)&set(A) and H<={e for e in E if set(e)<=set(B)}
        proper(C,{e for e in E if not set(e)&set(B)},n)
        K=[{c for c in range(9)if all(C[v]!=c for v in range(n)if v not in B and ed(u,v)in E)}for u in B]
        assert all(a=={0,1}for a in K)
        G=nx.Graph();G.add_nodes_from(B);G.add_edges_from(H);assert not nx.is_bipartite(G)
    print('Checked',name,len(profiles))
z=json.loads((D/'cross-triangle-Hall.json').read_text());E=real(z);n=z['n'];A=z['triangle']
assert A==[81,86,90] and pairs(A)<=E
W=z['edge_removed_colourings'];assert set(tuple(w['edge'])for w in W)==pairs(A)
H=set(map(tuple,z['spokes']));assert H<=E
old=W[0]['colouring'][:80]
for q in W:
    c=q['colouring'];assert c[:80]==old
    proper(c,E-{tuple(q['edge'])},n)
F=set.intersection(*[{old[u]for u in range(80)if ed(u,v)in H}for v in A]);assert len(F)>=7
b=json.loads((D.parent/'2026-12-06-fifty-two-live-palette-redraw'/'control.json').read_text())
prior={norm(map(int,q['colouring']))for q in b['live_blocker_certificates']+b['prior_blocker_certificates']}
B=b['routed_bank'];R={e for e in E if not set(e)&set(B)};K=set()
for q in z['preserved_B_profiles']:
    c=q['colouring'];proper(c,R,n)
    W=q['bank_subset'];H=set(q['hues'])
    assert norm(c)in prior and set(W)<=set(B)and len(H)>=10-len(W)
    assert all(H<={c[u]for u in range(n)if u not in B and ed(u,v)in E}for v in W)
    K.add(norm(c))
assert len(K)==len(z['preserved_B_profiles'])>=3
print('Checked: literal cross-bank triangle including all three ablations and',len(K),'independent earlier Hall profiles.')
